# Syntagmax Example Project: Personal Scheduler

A complete, error-free example of a [Syntagmax](https://github.com/flyvercity/syntagmax) project. It specifies a fictional "Personal Scheduler" application on four traced levels and doubles as an Obsidian vault.

## Levels and traceability

```text
STK  Stakeholder needs          Stakeholder Requirements/   [STK]   17 needs
 └─ SRS  System requirements    Personal Scheduler App/     [REQ]   19 requirements (18 traced, 1 derived)
     ├─ ARCH  Design elements   Architecture/               [ARCH]  11 elements
     │   └─ SRC  Source code    src/                        [SRC]   4 blocks in 3 modules
     └─ TEST  Verification      Verification/               [TEST]  18 test cases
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
  derive: no
  safety: no
  alloc: Calendar Module
  status: approved
  verify: test
```
````

Markers `[COM]`, `[DES]`, `[RATIO]`, `[COMMENT]` add commentary that `publish` renders. See the Syntagmax [Obsidian driver reference](https://github.com/flyvercity/syntagmax/blob/main/docs/reference/obsidian.md) and [metamodel reference](https://github.com/flyvercity/syntagmax/blob/main/docs/reference/metamodel.md).

## Continuous integration

- GitHub: `.github/workflows/syntagmax-analyze.yml` runs on push to `main` and on pull requests, and `syntagmax-publish.yml` is manual.
- GitLab: `.gitlab-ci.yml` runs analyze on merge requests and the default branch, and publish from the web.

## Impact analysis demo

Impact analysis compares each child with its parent's latest git commit time, so it needs a clean worktree and commit history. The tag `v1.0.0` marks the baseline. Use a scratch clone to see a stale link without changing this repository.

## Error examples

Deliberately broken artifacts are not on `main`. The branch `error-examples` adds them, so the reports show errors:

- `analyze`: an unknown `status` value (`SCHED-SRS-020`), a missing mandatory trace (`SCHED-SRS-021`), a duplicate ID (`SCHED-SRS-001`), a missing `component` (`ARCH-CAL-098`) and an invalid `method` (`TC-ERR-001`). It exits 1.
- `trace`: a broken parent reference to `SCHED-SRS-999` from `ARCH-CAL-099`, and an empty parent on `SCHED-SRS-021`.
- `impact`: stale links that follow from the commit history.
