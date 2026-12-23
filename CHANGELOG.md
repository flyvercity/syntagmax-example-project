# Change log

Plain-language log of changes made by the assistant, newest first.

## 2026-12-23 Merge simple-markdown-example into main, document branches

- **Commit:** merge commit on `main` (see `git log`), pushed to `origin/main`
- **Why:** You asked for the simple-markdown Verification format on `main`, and for the README to describe the branches.
- **What changed:**
  - Merged `simple-markdown-example` (18 test-case files in `*Tests` folders, TEST input set to `simple-markdown`).
  - Rewrote the README error section as a branch overview: `main`, `error-examples` and `fix/unquote-derive-safety`.
  - Local `main` had an unpushed merge of `fix/unquote-derive-safety` (`822b24a`). I did not push it. It is kept on the local branch `backup/main-with-derive-merge`, and `main` was reset to `origin/main` before the merge. The derive fix stays on its own branch for review.
- **Result:** `analyze` exits 0 with "No errors found".
- **Open points:** The derive fix still needs a pull request. `backup/main-with-derive-merge` exists only on this machine and can be deleted.

## 2026-12-23 Convert Verification to simple-markdown on branch simple-markdown-example

- **Commit:** on branch `simple-markdown-example`, pushed for review (not on `main`); see `git log`
- **Why:** You asked for a simple-markdown example with frontmatter. Each test case becomes one file, which shows the one-file-one-artifact model.
- **What changed:**
  - Replaced the four Obsidian files in `Verification/` with 18 files, one per test case, in four folders named `*Tests`: `Calendar Tests`, `Task Tests`, `Reminder Tests` and `Search Security and Retention Tests`.
  - Each file has `id`, `parent`, `method` and `status` in frontmatter, and the procedure as the body.
  - Set the TEST input to `driver = "simple-markdown"` in `.syntagmax/config.toml`.
  - Documented the format in `README.md`.
- **Result:** `analyze` exits 0 with "No errors found". Trace lists 19 TEST rows, including two rows for `TC-SEC-003`, which has two parents. Publish renders 18 test sections.
- **Open points:** The branch is based on `main`. It does not include the error examples or the derive fix.

## 2026-12-23 Stop tracking .obsidian, push main and tag v1.0.0

- **Commit:** 06befee (stop tracking `.obsidian`), 6f1d4e4 (explicit `strict_line_breaks`); pushed to `origin/main`
- **Why:** Obsidian keeps per-user workspace state in `.obsidian/`, and that should not be in the repo. The example also needs to analyze and publish on a fresh CI checkout.
- **What changed:**
  - Added `.obsidian/` to `.gitignore` and removed the folder from the index. The files stay on disk.
  - Set `strict_line_breaks = false` in `.syntagmax/config.toml`. Before, the value came from `.obsidian/app.json`, so a fresh checkout defaulted to strict mode.
  - Pushed `main` to `origin`. Tag `v1.0.0` (annotated, on `77c4836`, the commit used for the impact demo) was pushed to `origin` too.
- **Result:** In a clean clone of `6f1d4e4`, `analyze` exits 0 with "No errors found", and `publish` completes. The clone logs one warning: `integration = true` cannot find `.obsidian/app.json`, so attachment paths fall back to a vault-wide image scan.
- **Open points:**
  - The CI check logs the missing `app.json` warning on every run. Set `integration = false` if you do not need vault attachment resolution.
  - `v1.0.0` points at `77c4836`, so it does not include the two housekeeping commits.

## 2026-12-23 Add source code level, tag v1.0.0, demo impact analysis

- **Commit:** the commit tagged `v1.0.0` (this entry's commit; the hash is in `git log`)
- **Why:** The example needed the code level so that SRC artifacts can show the full chain down to implementation. Tagging gives impact analysis a baseline.
- **What changed:**
  - Added `src/recurrence.py`, `src/reminders.py` and `src/tasks.py`. Four SRC blocks implement the recurrence engine, the reminder trigger and snooze logic, and the task and list repository.
  - Added the `SRC` artifact type and `trace from SRC to ARCH is mandatory` to `.syntagmax/project.syntagmax`, with a `src` input in `.syntagmax/config.toml`.
  - Added a publish table for SRC blocks in `.syntagmax/publish.yaml`.
  - Added `via timestamp` to every trace rule. Without it, impact analysis never marks a link as stale. The grammar takes `via` before the `if` condition.
  - Updated `README.md` with the source level and the impact analysis demo.
- **Result:** `syntagmax analyze` exits 0 with "No errors found". `trace --child SRC --parent ARCH` returns four rows. The three modules compile and their functions return the values their docstrings describe.
- **Open points:**
  - The source code is a minimal illustration. It has no tests.
  - The tag exists only locally. Nothing has been pushed.

## 2026-12-23 Remove error cases and grow into a four-level example

- **Commit:** a736f1b
- **Why:** The repository should be a clean, fully working example of Syntagmax. It held deliberate error cases and only one level of requirements, so tracing, impact and coverage could not be shown.
- **What changed:**
  - Removed `3 Test examples` (empty ids, a broken formula, `id: TBD`) and the filler file `2.1.0 content.md`.
  - Added a stakeholder level (`Stakeholder Requirements/`, 17 needs). Existing `parent` references such as `CAL-STK-001` now resolve.
  - Added a design level (`Architecture/`, 11 elements) and a verification level (`Verification/`, 18 test cases).
  - Turned unmarked "shall" paragraphs into requirements `SCHED-SRS-015` to `SCHED-SRS-019`; `SCHED-SRS-019` is a derived requirement with no parent.
  - Normalized the YAML (quoted `'no'` values), removed the "For test purpose" comments, and set `status` and `verify` on every requirement.
  - Extended `project.syntagmax` with `STK`, `ARCH`, `TEST`, `status`, `verify` and trace rules. Added inputs to `config.toml`, set `requirement_type = "SRS"` for metrics, and added publish rendering for the new types.
  - CI: analyze now runs on push and pull request with full git history, exports three trace matrices, and uploads the real output paths (`.syntagmax/outputs/`, the old `reports/` path did not exist).
  - Added `README.md`.
- **Result:** `syntagmax analyze` exits 0 with "No errors found" (19 requirements: 15 approved, 3 draft, 1 TBD). `trace` for SRS to STK, ARCH to SRS and TEST to SRS, and `publish --all --single`, all run.
- **Open points:**
  - `parent` on SRS is now `optional` in the metamodel, with the "mandatory unless derived" rule expressed as `trace from SRS to STK is mandatory if not derive`. A mandatory parent that is conditional on `derive` made Syntagmax report a derived requirement without a parent as an error.
  - No source code level (SRC) exists. `analyze impact` and baselines need git tags matching `vX.Y.Z`; none exist yet.
  - CI workflows were not run on a hosted runner.
