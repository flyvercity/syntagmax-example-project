# Change log

Plain-language log of changes made by the assistant, newest first.

## 2026-12-23 Add deliberate error examples on branch error-examples

- **Commit:** on branch `error-examples`, pushed for review (not on `main`); see `git log`
- **Why:** You asked for errors that show in the analyze, trace and impact reports. The error cases stay off `main`, as the earlier request asked.
- **What changed:**
  - Added `Architecture/Error examples.md`, `Verification/Error examples.md` and `2.1.4 Error examples.md`.
  - The errors: an unknown status value, a missing mandatory trace, a duplicate ID, a missing `component`, an unknown parent reference and an invalid `method`.
  - Updated the README error section to list them.
- **Result:** `analyze` reports 7 errors and exits 1. Trace shows the broken parent and the empty parent. Impact reports 4 outdated SRC links. Those outdated links come from the derive and fence fix on `fix/unquote-derive-safety`, which changed ARCH files after the SRC blocks were committed. They are real stale links under the rules.
- **Open points:** Impact analysis needs a clean worktree, so this branch is committed before the report is run.

## 2026-12-23 Unquote derive and safety values, fix stray fence characters

- **Commit:** on branch `fix/unquote-derive-safety`, pushed for review (not on `main`)
- **Why:** The `derive` and `safety` values were written as `'no'` and `'yes'`, which made the YAML inconsistent with the rest of the example. The `Architecture` and `Verification` files also had a stray `n` after the closing fence of 29 YAML blocks, so the fence was not a plain closing fence.
- **What changed:**
  - Removed the single quotes from `derive` and `safety` in all SRS requirements and in the README cheatsheet (40 lines).
  - Removed the stray `n` from the closing fences in the eight `Architecture` and `Verification` files.
- **Result:** `syntagmax analyze` exits 0 with "No errors found". The working tree has no stray fence lines.
- **Open points:** None.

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
