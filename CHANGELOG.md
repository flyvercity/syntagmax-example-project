# Change log

Plain-language log of changes made by the assistant, newest first.

## 2026-12-23 Remove error cases and grow into a four-level example

- **Commit:** not committed yet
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
