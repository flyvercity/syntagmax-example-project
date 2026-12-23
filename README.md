# Syntagmax Example Project: Personal Scheduler

A complete, error-free example of a [Syntagmax](https://github.com/flyvercity/syntagmax) project. It specifies a fictional "Personal Scheduler" application on four traced levels and doubles as an Obsidian vault.

## Levels and traceability

```text
STK  Stakeholder needs          Stakeholder Requirements/   [STK]   17 needs
 └─ SRS  System requirements    Personal Scheduler App/     [REQ]   19 requirements (18 traced, 1 derived)
     ├─ ARCH  Design elements   Architecture/               [ARCH]  11 elements
     │   └─ SRC  Source code    src/                        [SRC]   4 blocks in 3 modules
     └─ TEST  Verification      Verification/*Tests/        [TEST]  18 test cases, one file each
```

Each artifact links to its parent through the `parent` attribute. The rules are in `.syntagmax/project.syntagmax`:

- every SRS traces to an STK unless it is `derive: 'no'` (`SCHED-SRS-019` is derived and has no parent);
- every ARCH and every TEST traces to at least one SRS;
- every SRC block traces to an ARCH element.

Source blocks use the text driver: `# [< id=SRC-CAL-001 parent=ARCH-CAL-002 >>>` ... `# >]` in the Python files under `src/`.

Inputs are declared in `.syntagmax/config.toml`. Obsidian users get clickable links such as `[[Stakeholder Requirements#CAL-STK-001|CAL-STK-001]]` from SRS to STK.

## Try it

Install with `uv tool install syntagmax`, then run from the repository root:

```powershell
syntagmax --render-tree analyze                      # validate, metrics, tree; exit code 1 on errors
syntagmax analyze impact                             # suspicious links, needs git history
syntagmax trace --child SRS  --parent STK            # SRS -> STK matrix (CSV)
syntagmax trace --child ARCH --parent SRS
syntagmax trace --child TEST --parent SRS
syntagmax trace --child SRC  --parent ARCH
syntagmax publish --all --single                     # one Markdown document
syntagmax --no-git analyze                           # skip git history, faster
```

Outputs go to `.syntagmax/outputs/` (ignored by git): `report.md`, `trace/`, `publish/published.md`.

The expected result of `syntagmax analyze` is **No errors found**, with 19 requirements: 15 approved, 3 draft and 1 TBD.

## Authoring cheatsheet

Artifacts are Markdown paragraphs that start with a marker and end with a YAML block:

````markdown
[REQ] The application **shall** ...
[LINKS] [[Stakeholder Requirements#CAL-STK-001|CAL-STK-001]]
```yaml
attrs:
  id: SCHED-SRS-001
  parent: CAL-STK-001
  derive: 'no'
  safety: 'no'
  alloc: Calendar Module
  status: approved
  verify: test
```
````

Markers `[COM]`, `[DES]`, `[RATIO]`, `[COMMENT]` add commentary that `publish` renders. See the Syntagmax [Obsidian driver reference](https://github.com/flyvercity/syntagmax/blob/main/docs/reference/obsidian.md) and [metamodel reference](https://github.com/flyvercity/syntagmax/blob/main/docs/reference/metamodel.md).

## Test case files (simple-markdown)

Test cases use the `simple-markdown` driver. Each file holds one test case: the attributes go in frontmatter, and the procedure is the body. The files sit in folders whose names end in `Tests`, such as `Verification/Calendar Tests/`. The driver takes the ID from the `id` key, or from the file name if that key is absent.

```markdown
---
id: TC-SEC-003
parent:
  - SCHED-SRS-017
  - SCHED-SRS-018
method: inspection
status: planned
---

Inspect the sync service purge job schedule and the sync settings screen for the retention notice.
```

## Continuous integration

- GitHub: `.github/workflows/syntagmax-analyze.yml` runs on push to `main` and on pull requests, and `syntagmax-publish.yml` is manual.
- GitLab: `.gitlab-ci.yml` runs analyze on merge requests and the default branch, and publish from the web.

## Impact analysis demo

Impact analysis compares each child with its parent's latest git commit time, so it needs a clean worktree and commit history. The tag `v1.0.0` marks the baseline. Use a scratch clone to see a stale link without changing this repository.

## Branches

- `main`: the clean example. `analyze` reports no errors.
- `error-examples`: the same project with deliberately broken artifacts. `analyze` reports 7 errors and exits 1, `trace` shows a broken and an empty parent, and `impact` shows stale links. Use it to demonstrate the error reports.
- `fix/unquote-derive-safety`: writes `derive` and `safety` without quotes, and fixes a stray `n` after the closing fences in `Architecture/` and `Verification/`. It is not merged into `main` yet.
