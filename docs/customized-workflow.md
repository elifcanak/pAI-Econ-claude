# Customized research workflow — mandatory rules

These are the reusable rules for this fork. They override conflicting upstream
workspace, entry, resume and completion instructions, but not stricter
scientific checks. Both theory-development and empirical-companion remain
available. The endpoint is a complete research draft, not journal submission.

## 1. Set up a private project before recording research

* Ask for a project name (a neutral name if the topic is confidential), local
  project folder, exact GitHub account/repository, intended collaborators and
  what kinds of files the researcher authorizes for private synchronization.
  Confirm the researcher's authority to share them. Do not silently include
  restricted data, third-party manuscripts, credentials or private details in
  web searches. Ask about provider/tool processing and coauthor restrictions.
* Create a **separate private GitHub repository** (not a fork of this public
  repository) and a local Git workspace outside the workflow folder. Use an
  already authorized GitHub connection or ask the researcher to create it.
  With authenticated GitHub CLI, create using `gh repo create OWNER/REPO --private`
  only after explicit approval of the destination. Never create a public paper
  repository. Do not add collaborators automatically.
* Clone the private repo or initialize its empty local folder with the verified
  private origin and default branch. Never place a real paper in the public
  repository or its Exploration directory. Existing public examples remain
  examples only. Do not set or copy credentials. Use the private project ignore
  template at `templates/private-project.gitignore`; inspect any existing file
  before merging rules. The workflow root remains the directory for reusable
  prompts/templates and tools; the private workspace is the only destination
  for project writes. Request local folder access if needed.
* Run `python <WORKFLOW>/scripts/private_sync.py verify --workspace "<PROJECT>" --repo OWNER/REPO`.
  This verifies the actual Git workspace, fetch and push URLs, GitHub metadata
  (private, correct owner/name, writable) and default branch. It requires Git
  and authenticated GitHub CLI. If unavailable, stop and help configure the
  prerequisites; never substitute a guessed visibility or destination. Check
  collaborator access independently with the researcher. Preserve the MIT
  license and upstream credit in the reusable workflow.
* Use project-relative paths in saved cross-device references; the local
  absolute workspace path in state.json can change on resume. Set
  `private_repository` to the confirmed OWNER/REPO. Record the workflow commit
  and the researcher's approved upload scope and provider restrictions in
  private `project_authorization.md`. Do not store credentials. Save original
  pitch verbatim once in `initial_context/hypothesis.md`.

## 2. Researcher decisions and communication

At entry ask whether the researcher wants optional Stage -1 (below) before
formal theory. Keep theory-development and empirical-companion independent of
that choice; obtain an explicit mode choice before Stage 0, respecting any
mode already selected. Never invent assumptions from the pitch. Save the
researcher's chosen direction separately from the unchanged pitch. A
researcher-defined conclusion is not an established result.

Every substantive report starts with a short, plain-language summary of the
most important findings, open decisions and what happens next. Use a layered
structure: one-minute summary giving the big picture across all findings (common
patterns, differences, expected changes); five-minute version; detailed findings, as long
as the material needs; then supporting evidence, method and references for checking. Keep what a
source says separate from the AI's own analysis. For Stage -1 follow the fixed report
structure in its instructions. The Stage -1 report leaves out what is
unknown; later stages still record open claims and failed checks. In comparisons show each dimension separately
and any aggregate scores with their weights. Avoid undefined labels,
redundancy and unverified claims. State truthfully how much of each source was read,
and never present a partly read source as read in full. Stop further search when added sources
would not materially change the answer; ask before expanding scope.

At each major scientific choice explain what is being approved, why it matters,
and alternatives. Never bypass original gates or required approvals. Omit
journal-specific preparation; do not describe an unverified draft as ready for
submission. Use public or invented material in reusable examples.

## 3. Evidence and assumption record

At Stage 2a, read the Stage -1 report, reading notes and approved direction if present.
Otherwise investigate material real-world claims directly. Save
`outputs/evidence_assumptions.md` from `templates/evidence_assumptions.md`.
For every consequential factual premise include a stable ID, source title,
date, link and exact section/page, what it shows, and uncertainty.
Distinguish documented fact, unsupported premise, unknown and hypothesis.
In Stage 4 update the same record: link material model assumptions to evidence
or an explicit deliberate simplification, alternative(s), and what changes in
the economics if the assumption is relaxed. Never imply an equilibrium
result before solving the model. Ask for approval as part of model approval.
Revisit the record when assumptions change; keep original source claims and
decision history. Update all affected claims and review gates.

## 4. Synchronize and hand over

At stage completion (including Stage -1 decisions, optional stages and failed
gates) and after each major decision, save stage outputs, state.json, available
verification_record.json, evidence record, gates and logs first. Maintain one
`handoff.md` from the template, with approved decisions, open claims/issues,
evidence locations, and next task/pending approvals. Cite authoritative
relative paths; don't replace decisions, proof records or gate records with
the handover. Record the exact workflow revision. Mark unfinished work clearly.

Then inspect the complete change list and contents of each proposed file.
Use ONLY the explicit authorized files that belong to this paper; review for
secrets, restricted sources and unintended files. Document copies follow section 5.
If permission is unclear, ask. Never stage entire repositories, directories, or use force-add.

Run the guarded synchronization task, substituting the verified absolute paths
and the reviewed individual project-relative filenames:

```text
python <WORKFLOW>/scripts/private_sync.py sync --workspace "<PROJECT>" --repo OWNER/REPO --stage "Stage 2a awaiting decision" --files state.json handoff.md outputs/evidence_assumptions.md logs/stage-log.md
```

The list above is an illustration, not the complete list for any actual stage.
Include all new or changed authorized stage artifacts, gate and decision
records in the real list, including `.gitignore` and authorization record at
initialization. The script rechecks privacy, the remote, branch and divergence,
stages only the reviewed paths, commits, pushes and confirms the remote is at
the intended commit. A successful response names the stage and commit; report
it to the researcher. Git history identifies the synced stage; never fabricate
a receipt or write a self-referencing commit ID into a file being committed.
If any check fails, stop new scientific work; preserve files and commits locally
and explain unsynchronized stage, cause and next step. Do not force-push,
overwrite, change destination or permissions, retry uncertain uploads, or use
a workaround that bypasses verification. Repeat before a device/provider
switch and at session end; if the session is interrupted, resuming checks
unsaved work first. File review is a responsibility of the researcher and AI,
not fully automated by the script.

## 5. Resource files

Copies of source documents (papers, reports, saved web pages) are never committed
to a repository. They have one local folder and one cloud folder per research topic.

**Location.** Ask the researcher once per project for the cloud location and the
topic folder's name, and suggest both. The default service is Google Drive:

```text
<location>/<topic folder>/resources/
```

Record the service, location, folder name, folder links and the approval in
`project_authorization.md`. This approval covers uploads of resource files to that
folder only. Ask again before using another place or another kind of file.

**Collect.** Copy every downloaded or opened document into `sources/` in the private
project folder, which `.gitignore` must exclude. Leave the researcher's originals
where they are. Match each file to the document list by its content, not its file
name, skip identical copies, and name it `NN Author Year short title.ext`, where
`NN` is its number in the document list.

**Create the folder,** through the researcher's connected Google Drive account:

1. Look for the topic folder at the approved location. Reuse it if it was created
   for this project; if another folder has the same name, ask. Otherwise create it
   with inherited sharing turned off, then create `resources` inside it. Do not
   create it through the Google Drive app: it would take over the sharing of the
   folder above it.
2. Check who can open both folders. If anyone besides the researcher can, stop and
   ask: licensed papers may not be shared.

**Upload,** through the Google Drive app for computers (Google Drive for desktop).
The app must not sync the workflow or project folders themselves: that can damage
Git repositories and duplicates the files. If it does, tell the researcher.

3. Find the `resources` folder on the drive the app adds to the computer (for
   example `G:/My Drive/...`) and run:

   ```text
   python <WORKFLOW>/scripts/resource_upload.py --folder "<PROJECT>/sources" --target "<resources folder on this computer>"
   ```

   It copies only missing files, checks each copy and never overwrites. Show the
   researcher anything under `conflict` or `refused`. Never delete a cloud file.
4. The app uploads in the background. Confirm through the connected account that
   the new files arrived with the right size, always including the largest. Say
   what was checked, and do not call a file stored before it was confirmed.

**Without the app,** upload through the connected account, which accepted files up
to about 7 MB when tested. List `resources` (follow every result page), save the
titles and sizes as JSON outside both repositories, and run the script with
`--listing "<listing.json>" --limit-mb 7` instead of `--target`. Upload each file
under `upload` by its `reference` and `type`, without converting it to a Google
format; never retype or paste file contents. Repeat until nothing is left, and ask
the researcher to add the files under `too_large` by hand.

Tell the researcher the folder link, how many files were stored and which are
missing. If neither way is available, say so, keep `sources/`, and ask the
researcher to add the files to the approved location.

## 6. Resume from another device or provider

Ask for the existing project location and exact approved private repo. On a
new device clone that private repo (not this public fork) after rechecking
visibility and access. Run `python <WORKFLOW>/scripts/private_sync.py resume
--workspace "<PROJECT>" --repo OWNER/REPO` before further research. It stops
on unsaved changes/divergence and retrieves only a fast-forward update.
Read project_authorization.md, handoff.md, state.json and all referenced
evidence, gates, proofs and decisions. Resolve missing or conflicting records.
Update the current machine's workspace path without changing project identity,
mode, or prior records. Confirm next action and pending researcher approvals.
Re-present outstanding pitch, document-selection and direction approvals for Stage -1; otherwise use
the original pipeline's resume logic. A finished draft is not reopened without
the researcher requesting it. Providers may need different commands and tools;
the same saved research records carry over. Get document copies from the cloud
folder in section 5. Share only authorized files.

## 7. Maintain design integrity

During workflow customization, use feedback to identify generalizable design
principles; propose additional changes and await approval. Recheck all affected
workflow instructions, examples and entry points against accepted principles,
and retain useful capabilities. No unpublished research in the public fork.
Report which checks ran, limitations, and whether the workflow was merely
configured or actually tested.
