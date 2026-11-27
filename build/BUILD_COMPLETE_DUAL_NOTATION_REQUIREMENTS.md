# Build requirements — complete Arabic dual-notation PDFs

This is the fresh-build route for the corrected 722-unit MSA international and
Machrek readers.  The historical directory
`output/pdf/complete-722-r3-final-olsiz` is evidence from an earlier source
state and is explicitly rejected by the wrapper; none of its PDFs or receipts
may be treated as final for the current release.

## Inputs and authority

- Upstream comparison identity remains recorded per row in the closure
  manifest; the accepted Arabic target bytes are the live manifest hashes at
  the source-freeze point.
- `evidence/provenance/openlogic-control/CLOSURE_MANIFEST.csv`: exactly 722 accepted Arabic target rows.
- `source/locale/ar/content`: exactly 722 translated `.tex` files.
- One Arabic prose/formula-token source is used by both notation profiles.
- `evidence/notation/PROFILE_MAPPING.json` defines the typed presentation difference.

## TeX serialization

Every LuaLaTeX and BibTeX process tree must run while holding the machine-wide Windows mutex `Global\InterlanguageTeXSlotV1`. The supported entry point is:

```powershell
pwsh -NoProfile -File .\build\BUILD_DUAL_NOTATION.ps1 `
  -FinalOutputDirectory <new-empty-primary-output-directory> `
  -WorkDirectory <new-empty-primary-work-directory>
```

Both directories are mandatory, must be distinct and non-nested, and must not
be the stale historical root.  The wrapper acquires and releases the mutex
around the complete TeX process tree. Do not launch the inner script directly.
For acceptance, run the same command again with two different new empty replay
directories and do not use `-ResumeExisting` in either run.

## Component build

The build first writes `SOURCE_PROFILE_AUDIT.json` from the exact post-font-build
source state. It then creates two profile-specific reader components and two
profile-specific closure components, converges references with bounded passes,
rejects rerun requests and missing glyphs, applies the fail-closed
annotation-only RTL link-rectangle repair, and runs
`qa_dual_notation_pdfs.py`.

The ordinary upstream reader graph reaches 642 translated files. The closure component reaches the remaining 80 tracked files with import edges suppressed, so the disjoint union is 722.

## Standalone assembly

`assemble_complete_722_reader.py` appends each closure component to its matching reader. It:

1. preserves every component page content stream and concatenated extracted text;
2. rebuilds a balanced catalog-reachable named-destination tree;
3. prefixes all closure-local destinations with `closure-80.`;
4. converts every closure-to-reader `/GoToR` action into an internal `/GoTo` action;
5. imports the closure outline beneath one internal section; and
6. fails if pages, text, links, destinations, rectangles, page mode, or layout violate the recorded invariants.

The two release outputs are:

- `00_OPENLOGIC_ar_COMPLETE_722_UNIT_READER_INTERNATIONAL_NOTATION_OLP-0722.pdf`
- `01_OPENLOGIC_ar_COMPLETE_722_UNIT_READER_MACHREK_NOTATION_OLP-0722.pdf`

Component PDFs are reproducibility evidence only and are not public companion downloads.

## Acceptance gates

- Source/profile audit: PASS, 722/722, UTF-8/NFC, no BOM or raw BiDi controls.
- Component structural QA: PASS, zero failures.
- Standalone assembly receipts: PASS.
- Final page counts are read from the new assembly receipts; historical page
  counts are not acceptance constants.
- Final links: the assembly receipt must report zero `/GoToR`, broken internal
  destinations, or outside-page rectangles, and the two notation profiles must
  retain equal link semantics.
- Two independent, non-overlapping guarded builds in four distinct directories
  must be byte-identical for all six MSA artifacts.
- `audit_localized_tass.py` must inspect every page of all six primary PDFs.
- `render_r3_samples.py` must target a new empty render directory. Every
  inventoried PNG must be inspected at original image detail for clipping,
  overlap, missing glyphs, black boxes, formula reversal, profile leakage,
  headers, footers, page numbering, and section/closure transitions. The
  hash-bound `VISUAL_QA.json` must cover every inventory row.
- `finalize_r3_qa.py` must accept the primary/replay output and work roots and
  write PASS aggregate and reproducibility receipts only after all preceding
  gates pass.

## Fresh primary/replay acceptance commands

Run these only after the Arabic source, closure manifest, notation mapping, and
build scripts have been frozen. Replace `<SOURCE-SHA12>` with the first twelve
hexadecimal characters of the frozen source-tree identity; the four build roots
and render root must not already contain files.

```powershell
$msaRun = "msa-20260905-<SOURCE-SHA12>"
$msaPrimaryOutput = Join-Path (Resolve-Path .) "output\pdf\$msaRun-primary"
$msaPrimaryWork = Join-Path (Resolve-Path .) "tmp\pdfs\$msaRun-primary-work"
$msaReplayOutput = Join-Path (Resolve-Path .) "output\pdf\$msaRun-replay"
$msaReplayWork = Join-Path (Resolve-Path .) "tmp\pdfs\$msaRun-replay-work"
$msaRender = Join-Path (Resolve-Path .) "evidence\final-qa\$msaRun-renders"

pwsh -NoProfile -File .\build\BUILD_DUAL_NOTATION.ps1 `
  -FinalOutputDirectory $msaPrimaryOutput `
  -WorkDirectory $msaPrimaryWork

pwsh -NoProfile -File .\build\BUILD_DUAL_NOTATION.ps1 `
  -FinalOutputDirectory $msaReplayOutput `
  -WorkDirectory $msaReplayWork

python .\build\audit_localized_tass.py `
  --repo . `
  --edition-dir $msaPrimaryOutput `
  --output (Join-Path $msaPrimaryOutput "LOCALIZED_TASS_QA.json")

python .\build\render_r3_samples.py `
  --pdf-directory $msaPrimaryOutput `
  --output $msaRender `
  --dpi 144
```

Inspect every PNG named by `$msaRender\RENDER_INVENTORY.json` at original
image detail. Record one hash-bound `pages_inspected` row per inventory row in
`$msaPrimaryOutput\VISUAL_QA.json`, using schema
`openlogic-r3-visual-qa-v2`; do not mark a row PASS without inspecting it.
Then run the aggregate gate:

```powershell
python .\build\finalize_r3_qa.py `
  --repo . `
  --primary $msaPrimaryOutput `
  --replay $msaReplayOutput `
  --work-primary $msaPrimaryWork `
  --work-replay $msaReplayWork
```

Acceptance requires exit code zero plus PASS in
`OPENLOGIC_ar_COMPLETE_722_DUAL_NOTATION_QA.json` and
`REPRODUCIBILITY.json`. A successful first build, an assembly-only replay, a
resumed profile checkpoint, or a render inventory without page-by-page visual
observations is insufficient.
