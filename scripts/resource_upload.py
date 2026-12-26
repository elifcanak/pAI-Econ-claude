#!/usr/bin/env python3
"""Store copies of resource files in the researcher's cloud folder.

--target   copies missing files into a folder that a storage app (such as
           Google Drive for desktop) synchronizes, and checks each copy.
--listing  copies nothing: compares the local folder with a list of the files
           now in the cloud, and shows what is still missing.

It never overwrites or deletes a file.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

TYPES = {".pdf": "application/pdf", ".html": "text/html", ".htm": "text/html",
         ".txt": "text/plain", ".md": "text/markdown", ".csv": "text/csv",
         ".epub": "application/epub+zip",
         ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
         ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
         ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation"}


def local_files(folder):
    folder = Path(folder).resolve(strict=True)
    if not folder.is_dir():
        raise ValueError("Expected a folder of resource files.")
    good, refused = [], []
    for p in sorted(folder.iterdir(), key=lambda x: x.name.lower()):
        if p.is_symlink() or not p.is_file():
            refused.append((p.name, "not a regular file"))
        elif p.suffix.lower() not in TYPES:
            refused.append((p.name, "file type not on the list"))
        elif p.stat().st_size == 0:
            refused.append((p.name, "empty file"))
        else:
            good.append(p)
    return good, refused


def compare(folder, listing, limit_mb=None):
    """listing: [{"title": ..., "fileSize": ...}] as the cloud folder shows it."""
    files, refused = local_files(folder)
    remote = {}
    for item in listing:
        remote.setdefault(item["title"], []).append(int(item.get("fileSize") or 0))
    result = {"upload": [], "stored": [], "conflict": [], "too_large": [],
              "refused": refused,
              "only_in_cloud": sorted(set(remote) - {p.name for p in files})}
    for p in files:
        sizes = remote.get(p.name)
        if sizes is None and limit_mb and p.stat().st_size > limit_mb * 1_000_000:
            result["too_large"].append(p.name)
        elif sizes is None:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            result["upload"].append({
                "title": p.name, "type": TYPES[p.suffix.lower()],
                "size": p.stat().st_size,
                "reference": f"sha256:{digest}:{p.as_posix()}"})
        elif sizes == [p.stat().st_size]:
            result["stored"].append(p.name)
        else:
            # Never overwrite: a different size or a duplicate needs a decision.
            result["conflict"].append(p.name)
    return result


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy(folder, target):
    """Copy missing files into an existing synchronized folder and check them."""
    folder, target = Path(folder).resolve(strict=True), Path(target).resolve(strict=True)
    if not target.is_dir() or target == folder:
        raise ValueError("Expected an existing cloud folder, separate from the local one.")
    files, refused = local_files(folder)
    result = {"copied": [], "stored": [], "conflict": [], "refused": refused}
    for p in files:
        goal = target / p.name
        if goal.exists():
            result["stored" if digest(goal) == digest(p) else "conflict"].append(p.name)
            continue
        with p.open("rb") as src, goal.open("xb") as dst:  # "x": never overwrite
            shutil.copyfileobj(src, dst)
        if digest(goal) != digest(p):
            raise ValueError(f"Copy of {p.name} does not match; inspect it.")
        result["copied"].append(p.name)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", required=True, type=Path)
    where = parser.add_mutually_exclusive_group()
    where.add_argument("--target", type=Path,
                       help="existing folder synchronized by the storage app")
    where.add_argument("--listing", type=Path,
                       help="JSON list of the files now in the cloud folder")
    parser.add_argument("--limit-mb", type=float,
                        help="largest file the storage connection accepts")
    args = parser.parse_args()
    try:
        if args.target:
            result = copy(args.folder, args.target)
        else:
            listing = json.loads(args.listing.read_text(encoding="utf-8")) if args.listing else []
            result = compare(args.folder, listing, args.limit_mb)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"STOP: {e}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=1, ensure_ascii=False))
    done = not any(result.get(k) for k in ("upload", "conflict", "refused", "too_large"))
    print(("ALL COPIED" if args.target else "ALL STORED") if done else "NOT COMPLETE", file=sys.stderr)
    return 0 if done else 1


if __name__ == "__main__":
    raise SystemExit(main())
