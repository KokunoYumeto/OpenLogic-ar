**GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.**

# إعادة بناء الطبعة العربية التراثية، 30 نوفمبر 2026

Current build and packaging are AI-produced. Earlier translation and integration credits remain in the two canonical title/provenance sources. This build does not assert a comprehensive human Arabic review.

## What this source bundle contains

The complete edition has 722 explicitly ordered units: 642 in the canonical reader and 80 in the closure supplement. The authoritative Classical units are under `source/locale/ar-classical/content`; their reversible notation presentation is under `source/locale/ar-classical-presentation/content`. The exact MSA comparison tree under `source/locale/ar/content` is a validator dependency. It is not used as the Classical typesetting body. The unchanged recorder-routing validator verifies that the reader and closure read their exact disjoint presentation sets, covering all 722 units.

`00-CLASSICAL-02_OPENLOGIC_ar_R3_CUMULATIVE.tex` is the complete editable archival aggregate. Its marked body ranges contain every current presentation unit exactly, with inverse lineage to the authoritative Classical tree. As in the supplied toolchain, this is an archival aggregate with a bound reconstruction/build recipe, **not a one-pass TeX master**. Its canonical projections are compiled separately and then joined. The aggregate receipt records each exact byte range, graph order, implementation dependency, source identity, and the recipe.

The unit files have not been silently edited to make TeX compile. Every finite control, notation carrier, or layout repair is admitted by exact whole-file SHA-256, byte count, line number, and before/after source text in `evidence/classical/source-update-20261130/BUILD_INPUT_FIXES.json` and `CLOSURE_BUILD_INPUT_FIXES.json`. The generated Lua input-buffer callbacks apply those substitutions only while compiling, fail on a source/occurrence mismatch, and leave the unit bytes unchanged. Trailing ordinary-space projection is explicitly measured and recorded; the raw-source admission still includes those spaces.

## Required runtime

The accepted build used LuaHBTeX 1.18.0 (TeX Live 2025/dev, Debian), with a LaTeX 2026-11-01 format and the exact package/font environment recorded in the engine, dependency, and runtime-probe receipts. `lualatex`, `bibtex`, Python 3 with `pypdf`, `pdfplumber`, and PyMuPDF (`fitz`) are required. The portable guard requires POSIX `fcntl.flock`.

Scheherazade 2.100 Regular/Bold and XITS Math 1.302 are bundled and pinned. Do not substitute newer fonts under the same acceptance claim. Standard TeX dependencies include memoir, Babel/Arabic, fontspec, unicode-math, amsmath, mathtools, cleveref, hyperref, graphics/adjustbox, PGF/TikZ, forest, bussproofs, proof/tree/table packages, cmbright and hfbright with its map enabled, and the font/package dependencies captured by the final recorder and paired-probe receipts. Downloaded third-party executables and an entire TeX distribution are deliberately not duplicated in this source archive. The overall delivery's environment and command records state how the accepted runtime was installed.

The wrapper uses an installed TeX distribution by default. To reproduce the task's explicitly staged TeX overlay, set `OLP_TEX_RUNTIME` to its runtime root containing `tex`, `formats`, and `texcache`; the runner then constructs the recorded TeX search paths. `SOURCE_DATE_EPOCH`, `FORCE_SOURCE_DATE`, timezone, canonical job names, and engine switches are set by the runner. Avoid another active Open Logic Classical engine job: the portable wrapper takes an exclusive shared lock named `openlogic-classical-tex-20261130.lock` in the system temporary directory.

## Canonical build

From the extracted bundle root, use a new output directory:

```sh
python build/BUILD_CLASSICAL_PORTABLE_20261130.py --repo . --output-dir output/rebuild-20261130
```

The driver verifies exact source succession, reversible final materialization, and the current overlay successor; runs the reader, BibTeX, and further reader passes to byte-stable auxiliary convergence; compiles and converges the closure; regenerates the paired LTR/RTL runtime fixture; executes the current production closure gate; repairs the precisely admitted PDF link rectangles through the unchanged strict repair implementation; and invokes the unchanged original 722-unit PDF assembler.

To reconstruct the editable cumulative file from these unchanged accepted sources, use a new output and receipt path. The shipped current graphs and recipe bind the exact source bytes and compile-time substitutions:

```sh
python build/assemble_complete_722_tex.py \
  --repo . --role classical-eastern-rtl \
  --reader-master source/locale/ar-classical/open-logic-complete-ar-classical-eastern-rtl.tex \
  --reader-wrapper source/locale/ar-classical/open-logic-complete-ar-classical-eastern-rtl.tex \
  --closure-master source/locale/ar-classical/open-logic-closure-supplement-ar-classical-eastern-rtl.tex \
  --closure-wrapper source/locale/ar-classical/open-logic-closure-supplement-ar-classical-eastern-rtl.tex \
  --reader-graph evidence/classical/current-build-20261130/graphs/classical-eastern-rtl-reader-642.graph.json \
  --closure-graph evidence/classical/current-build-20261130/graphs/classical-eastern-rtl-closure-80.graph.json \
  --reconciliation evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json \
  --presentation-mapping evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json \
  --classical-decision-ledger evidence/classical/NOTATION_MATERIALIZATION_DECISIONS.json \
  --assembler build/assemble_classical_722_reader.py \
  --output output/rebuild-20261130/CUMULATIVE.tex \
  --receipt output/rebuild-20261130/CUMULATIVE_RECEIPT.json
```

`build/verify_current_classical_aggregate_20261130.py` independently extracts all 722 body ranges and all four driver/wrapper ranges, compares their exact bytes and inverse bindings, and binds them to the converged canonical projections. A changed source or build recipe requires its own explicit successor; `build/create_current_build_recipe_20261130.py` accepts only passing current production and link gates and refuses to overwrite an existing recipe.

A changed runtime may yield different PDF bytes or glyph coordinates. The strict link successor intentionally rejects an unadmitted PDF. In that case retain the failure, inspect the actual current glyph spans and source targets, and create a separately reviewed SHA-bound successor admission. Do not alter the original repair algorithm, widen its tolerances, or change expected counts merely to get a green result. The current admission is `evidence/classical/source-update-20261130/CURRENT_LINK_ADMISSION.json`.

The original PowerShell entrypoints and historical validators remain in `build`. Their original process guard requires Windows. This edition's POSIX execution and cumulative-pair commit are explicitly separate successors; they make no claim to Windows non-delete-sharing semantics. POSIX final-file commits use exclusive no-overwrite creation, open-descriptor/path identity checks, byte readbacks, fsync, and advisory locking.

## Verification and evidence boundaries

The current closure gate is `build/validate_classical_production_closure_20261130.py`. It recomputes all 722 exact forward/inverse November source transitions, replays the unchanged original overlay validator on the exact inverse predecessor, verifies final notation materialization, retains the original U14/U16 static checks and exact recorder routing, regenerates both runtime callbacks in memory and compares their bytes, checks converged engine state, rejects any overfull box above 2 pt, missing glyph, TeX error, undefined reference/citation, or rerun requirement, checks embedded fonts and ToUnicode maps, and recomputes the fresh 42-case paired runtime fixture's glyph/geometry results. It also compares all theorem-list values, types, order and destinations with the exact predecessors after removing only unintended formatter grouping braces, and checks that every canonical equation label agrees with its cleveref companion without changing the canonical value or destination.

The supplied historical strict RTL validator expects a v7 fixture whose producer and complete fixture input closure were not supplied. Its honest failed/unavailable attempt is retained. The current paired fixture and production closure are new explicit schemas with their actual scope; they are not represented as a historical v7 pass.

The original source/translation acceptance evidence is retained as background and inverse predecessor authority. Current exact source and notation checks do not imply a new human semantic translation certification. Findings in fixed prose are reported separately instead of silently changing the translation.

Complete-page visual review is separate from engine diagnostics. Its journals identify the exact component PDF and decoded page raster. The final assembly is accepted only when each final page's decoded raster is identical to its accepted reviewed component page; link-rectangle repairs must preserve page content. Layout repairs invalidate any old page review whose pixels change. No receipt in this bundle should be read as claiming an unperformed human review.

`SOURCE_BUNDLE_MANIFEST.json` lists every member except itself and binds its byte count and SHA-256. Its ordered tree hash uses UTF-8 path bytes and raw file bytes with 8-byte big-endian lengths. The source-package receipt verifies CRCs, unique member names, every member's exact readback, and the complete tree hash. The earlier source-bundle manifest and graph inventories are retained only as explicit predecessor records; obsolete attached archives, old reader PDFs, old cumulative duplicates, engine caches, and downloaded executables are excluded.
