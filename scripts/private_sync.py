#!/usr/bin/env python3
"""Verify and sync one explicitly authorized private research repository.

Requires Git and an authenticated GitHub CLI (gh). No credentials are stored
here. This is a guardrail, not a substitute for human review of file contents.
"""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

WORKFLOW = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+")
FORBIDDEN = {".git", ".env", ".venv", "venv", "__pycache__", "node_modules",
             "id_rsa", "id_ed25519", "credentials", "credentials.json",
             "secrets", "secrets.json", ".git-credentials"}
SAFE_SUFFIXES = {".md", ".txt", ".json", ".tex", ".bib", ".pdf", ".py", ".r",
                 ".m", ".csv", ".png", ".svg", ".lean", ".toml", ".yaml", ".yml",
                 ".ipynb", ".jl", ".do", ".log", ".tsv"}


class SafetyError(Exception):
    pass


def fail(message):
    raise SafetyError(message)


def run(args, cwd=None, allow_fail=False):
    try:
        p = subprocess.run(args, cwd=cwd, capture_output=True, encoding="utf-8",
                           errors="replace", timeout=120, check=False)
    except (OSError, subprocess.TimeoutExpired):
        fail(f"{args[0]} unavailable or timed out; no further operation attempted.")
    if p.returncode and not allow_fail:
        # Do not echo possibly credential-bearing URLs or private file content.
        fail(f"{args[0]} {args[1]} failed (exit {p.returncode}). Inspect locally.")
    return p


def git(root, *args, allow_fail=False):
    return run(["git", "-C", str(root), *args], allow_fail=allow_fail)


def verify(root, repo):
    root = Path(root).resolve(strict=True)
    if not NAME.fullmatch(repo):
        fail("Expected the researcher-approved OWNER/REPO name.")
    if root == WORKFLOW or WORKFLOW in root.parents:
        fail("Research workspace must be outside the public workflow folder.")
    top = Path(git(root, "rev-parse", "--show-toplevel").stdout.strip()).resolve()
    if top != root:
        fail("Workspace must be the root of its own Git repository.")
    if git(root, "remote").stdout.split() != ["origin"]:
        fail("Expected exactly one Git remote named origin; ask before changing it.")
    allowed = {f"https://github.com/{repo}", f"https://github.com/{repo}.git",
               f"git@github.com:{repo}.git", f"ssh://git@github.com/{repo}.git"}
    for opts in [("--all",), ("--push", "--all")]:
        urls = git(root, "remote", "get-url", *opts, "origin").stdout.splitlines()
        if len(urls) != 1 or urls[0].lower() not in {u.lower() for u in allowed}:
            fail("Fetch or push destination does not match the authorized GitHub repository.")
    try:
        info = json.loads(run(["gh", "api", "--hostname", "github.com", f"repos/{repo}"]).stdout)
    except (ValueError, TypeError):
        fail("Could not verify GitHub repository metadata.")
    if (str(info.get("full_name", "")).lower() != repo.lower()
            or info.get("private") is not True or info.get("visibility") != "private"
            or info.get("archived") is True
            or not info.get("permissions", {}).get("push")):
        fail("Repository is not confirmed private, correctly owned and writable.")
    branch = git(root, "symbolic-ref", "--short", "HEAD").stdout.strip()
    if branch != info.get("default_branch"):
        fail("Current branch is not the verified repository's default branch.")
    return root, branch


def remote_head(root, branch):
    lines = git(root, "ls-remote", "--heads", "origin",
                f"refs/heads/{branch}").stdout.splitlines()
    if not lines:
        return None
    if len(lines) != 1 or lines[0].split("\t")[-1] != f"refs/heads/{branch}":
        fail("Could not identify the remote branch.")
    return lines[0].split("\t")[0]


def local_head(root):
    p = git(root, "rev-parse", "--verify", "HEAD", allow_fail=True)
    return p.stdout.strip() if p.returncode == 0 else None


def validate_path(root, raw):
    if "\\" in raw or ":" in raw or raw.startswith("/") or raw.startswith("-"):
        fail("Use explicit project-relative paths with forward slashes.")
    p = PurePosixPath(raw)
    if not p.parts or any(x in (".", "..") for x in raw.split("/")):
        fail("Unsafe relative path.")
    for part in p.parts:
        n = part.lower()
        if (n in FORBIDDEN or n.startswith(".env.") or n.endswith((".pem", ".key", ".pfx", ".p12"))
                or "secret" in n or "credential" in n):
            fail("A path appears to contain credentials, secrets or excluded material.")
    if p.name != ".gitignore" and p.suffix.lower() not in SAFE_SUFFIXES:
        fail("File type not approved by the default research-artifact guard. Ask the researcher.")
    actual = root.joinpath(*p.parts)
    if any((root.joinpath(*p.parts[:i])).is_symlink() for i in range(1, len(p.parts)+1)):
        fail("Symlinks are not allowed in an uploaded path.")
    if root not in actual.resolve().parents or (actual.exists() and not actual.is_file()):
        fail("Expected a single file inside the workspace, not a directory or link.")
    return p.as_posix()


def sync(root, repo, stage, files):
    root, branch = verify(root, repo)
    if not (root / "state.json").is_file() or not (root / "handoff.md").is_file():
        fail("Save the authoritative state and handover note before syncing.")
    if git(root, "diff", "--cached", "--name-only").stdout.strip():
        fail("Index contains previously staged changes; review them before synchronizing.")
    expected = remote_head(root, branch)
    if local_head(root) != expected:
        fail("Local and remote commits differ; reconcile without overwriting or force-pushing.")
    paths = sorted(set(validate_path(root, f) for f in files))
    if not paths:
        fail("Provide explicitly reviewed file paths. Broad staging is never allowed.")
    # Literal pathspecs prevent filenames from being interpreted as globs.
    git(root, "--literal-pathspecs", "add", "--", *paths)
    staged = set(git(root, "diff", "--cached", "--name-only", "-z").stdout.split("\0")) - {""}
    if not staged.issubset(set(paths)):
        fail("Unexpected staged files; no commit or push attempted.")
    if not staged:
        print(f"No authorized changes to commit for {stage}. Remote: {expected}")
        return
    # Check destination and branch again, immediately before committing and pushing.
    verify(root, repo)
    if remote_head(root, branch) != expected:
        fail("Remote changed while reviewing files. Stop and reconcile.")
    git(root, "commit", "-m", f"Research checkpoint: {stage}")
    commit = local_head(root)
    verify(root, repo)
    if remote_head(root, branch) != expected:
        fail("Remote changed before push. Local commit preserved; reconcile manually.")
    git(root, "push", "--porcelain", "origin", f"HEAD:refs/heads/{branch}")
    if remote_head(root, branch) != commit:
        fail("Could not confirm the intended commit arrived. Inspect before retrying.")
    print(f"SYNC VERIFIED: {repo} | stage={stage} | commit={commit}")


def resume(root, repo):
    root, branch = verify(root, repo)
    if git(root, "status", "--porcelain", "--untracked-files=all").stdout.strip():
        fail("Unsaved work exists. Preserve it and ask before reconciling.")
    remote = remote_head(root, branch)
    local = local_head(root)
    if not remote:
        fail("This private repository has no saved branch to resume.")
    if local != remote:
        git(root, "fetch", "origin", f"refs/heads/{branch}")
        if local and git(root, "merge-base", "--is-ancestor", local, remote,
                         allow_fail=True).returncode:
            fail("Local commits diverge from remote; no merge or overwrite performed.")
        git(root, "merge", "--ff-only", remote)
    if local_head(root) != remote_head(root, branch):
        fail("Could not verify the latest remote version.")
    print(f"RESUME VERIFIED: {repo} | commit={local_head(root)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["verify", "resume", "sync"])
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--stage")
    parser.add_argument("--files", nargs="+")
    args = parser.parse_args()
    try:
        if args.action == "verify":
            root, branch = verify(args.workspace, args.repo)
            print(f"PRIVATE VERIFIED: {args.repo} | {branch} | {root}")
        elif args.action == "resume":
            resume(args.workspace, args.repo)
        else:
            if not args.stage or not args.files:
                fail("sync requires --stage and --files (reviewed file paths).")
            sync(args.workspace, args.repo, args.stage, args.files)
    except (SafetyError, OSError, ValueError) as e:
        print(f"STOP: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
