# Classical Arabic build report — 30 November 2026

GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.

Report updated: 2026-11-30T21:31:07.400473+00:00.

## Release result and evidence boundary

The complete Classical edition contains **722 ordered source units: 642 in the reader and 80 in the closure supplement**. The canonical reader and closure have converged, the current source/runtime/routing/font/reference gates pass, the unchanged strict link-repair implementation and PDF assembler pass, and the cumulative and source ZIP have exact extraction/manifest/readback receipts. The assembled PDF has **1,162 pages**.

**The outer final complete-page review certificate reports PASS.** Its exact identity is recorded in the acceptance appendix below; the certificate, rather than an unbound narrative statement, specifies the accepted page census and decoded-raster comparison.

All authoritative Classical unit files and their generated presentation unit files remain byte-for-byte fixed. The build applies finite source-addressed control, notation and layout substitutions only while TeX reads them. Existing translation credits remain, the obsolete frontmatter DOI is removed, and separate November/current-run provenance is present. This is an AI-produced build and AI image review; no comprehensive human Arabic review or new human semantic translation certification is claimed.

| Deliverable | Bytes | SHA-256 |
|---|---:|---|
| Complete reader PDF | 10,555,121 | `f07b8e32c953cb027f3938eae0e944811dde01a08c5e727f5d65505c35896e7a` |
| Cumulative LaTeX archive | 5,520,534 | `baedba8c21a9c1d602be2f47b32ff906b46113b0a15bc71363f7e99d1734d934` |
| Rebuildable source ZIP | 13,949,063 | `97be0c570a5c84213d0b883bbb04f51021c7048e20095696fece222f19d5560d` |

The deliverables use the required names `00-CLASSICAL-01_OPENLOGIC_ar_R3_READER.pdf`, `00-CLASSICAL-02_OPENLOGIC_ar_R3_CUMULATIVE.tex`, and `00-CLASSICAL-03_OPENLOGIC_ar_R3_SOURCES.zip`. This report is the fourth Classical deliverable. Current machine-readable results are in `work_records/classical/final/FINAL_BUILD_SUMMARY.json`, `CHECKS.tsv`, and `CHECK_EVENTS.tsv`.

## Exact source and toolchain succession

The missing pinned verifier `build/five_source_successors_20260909.py` was restored from the supplied toolchain snapshot: **21,169 bytes**, SHA-256 **06de52a167749be664e0792f412b4b3a6ae86537c795c3967328a280cc455816**. Its identity equals the declared predecessor pin. The current source-successor module uses the existing toolchain's exact identity and replay primitives, and verifies every transition both backwards and forwards.

The 722-unit November ledger records **319 changed units and 403 unchanged units**. Each predecessor hash matches the supplied historical source-closure authority. The current authoritative tree SHA-256 is `5D86B3F66DE76EABECE240ABA0AA54D9AD949A67973BA670257129C70B353E16`; the current presentation tree SHA-256 is `A9516397B1833E7A949595E3ECD974608458A54624D9B334282C9D4B403F688A`. The fixed source identities and exact inverse lineage remain separate from claims about translation quality.

Final notation materialization is checked on all 722 units: 39,662 formula segments, 68,304 replacement records, 103,017 ASCII candidates and 13,089 Greek commands, with zero untreated candidates under the supplied classification policy and zero inverse reconstruction failures. This does not mean that every Latin letter or Western digit is replaced. Explicit object-language alphabets, literal code, fixed international identifiers, unregistered Greek symbols and declared protected macro carriers retain their source-defined notation.

The original unchanged overlay validator was actually rerun on exact Classical/MSA predecessors reconstructed from reversible ledgers. It passed on all 722 units, including 643 changed-prose reviews, 34 declared formal repairs, 3 structural repairs and 42 reviewed unchanged-prose units. The current closure then verifies exact November succession. This chain proves source identity and predecessor acceptance; it does not assert a new semantic approval of every November wording. Current fixed-text findings are retained in the shared `TEXT_FINDINGS.tsv` and the Classical raw-overlay records.

The seven original strict implementation files for overlay, historical RTL, recorder routing, U14/U16 static layout, link repair and PDF assembly retain their pinned hashes. Current successors are separately named and carry explicit predecessor records. They do not silently rewrite old receipts as if old checks had been rerun on current bytes.

## Current engine, font and reference results

| Component | Pages | Largest overfull hbox, pt | Largest overfull vbox, pt | TeX errors | Undefined references/citations | Missing-character diagnostics |
|---|---:|---:|---:|---:|---:|---:|
| reader | 1,011 | 0 | 0 | 0 | 0 | 0 |
| closure | 151 | 0 | 0 | 0 | 0 | 0 |

Both components have byte-stable auxiliary convergence and no remaining rerun request. The accepted engine is **LuaHBTeX1.18.0**, TeX Live2025/dev on Debian, using the locally rebuilt LaTeX2026-11-01 format and memoir3.8.5 dependency overlay. The exact command, environment, recorder, log and auxiliary identities are retained for each engine pass. The two final raw component identities are:

- Reader: `da1a3b0d61f829c2fab8b25edfb5c6e805cc6ed2a7a8d724424827e24c51905f`.
- Closure: `ecdda4aae902c60e1dba115782b0b4c1cb6385681c5dbe850bdf9a356c921094`.

Scheherazade2.100 Regular/Bold and XITS Math1.302 remain the pinned Arabic and mathematical faces. Missing cmbright/hfbright dependencies were installed and their map enabled; the final math font is embedded Type1, not a bitmap substitute. All used final PDF fonts are embedded with ToUnicode mappings, and the current font gate rejects Type3 fonts. Normal font-shape fallback warnings are retained and counted in the engine receipts (14 reader warnings and 3 closure warnings); the report does not falsely claim a warning-free log.

The fresh **42-case paired LTR/RTL runtime fixture** checks directional faces and physical glyph order against explicit LTR references, symmetric relations, delimiters, fractions, script levels/attachment, Eastern numeral atoms, fixed stems, URLs, code, arrays and proof geometry. Primary and replay outputs are byte-identical, and the validator recomputes glyph/geometry and exact transitive input identities. Its schema and stated scope are distinct from the unavailable historical v7 fixture.

The counter adapter was measured against all21actual saved formatter definitions. Exactly seven theorem/problem formats contained implementation grouping braces; it removes only those groups before the original digit mapper. All2,714reader/closure theorem-list records preserve their original type, value, order and destination. The exact producer is ntheorem's `@xnthm`, with thmtools acting as declaration wrapper; the earlier shorthand attribution to thmtools alone is explicitly corrected in `COUNTER_PRODUCER_ATTRIBUTION_REFINEMENT.json`.

All43manual source-tag occurrences were inventoried across722units. Of88reader equation labels, two ordinary-equation cleveref companions had stale automatic numbers despite correct canonical `(*)` values. Babel's physical-left equation box exported `@currentlabel` but omitted its cleveref companion. The scoped adapter exports that same companion value to the same outer display scope. The current gate requires every canonical equation value to agree with cleveref, and verifies unchanged canonical values and destinations against the predecessor. The already-correct align tag, ordinary numbering and following theorem state are preserved.

## Build-only corrections and their finite scope

The main ledger has **1,858 exact line bindings in 264 files**. The closure-only ledger has **5 bindings**. Each binding contains the complete original file SHA-256 and byte count, line number, original line and replacement line. Generation and production check all these values; the Lua callbacks also count actual openings/applications and fail on a mismatch. Only LuaTeX's measured removal of trailing U+0020 spaces is projected in the main input-buffer comparison; the raw-source admission includes those spaces exactly.

The two requested MSA display resets are present: the supplied November `Sequent(s)` definition already has the intended three-line layout, and the specified later Beth-definability language row is split into separate L1/L2 rows by the closure callback. An earlier mistaken identification of a different language display was explicitly refuted and corrected in `DISPLAY_RESET_REFINEMENT.json`.

The finite repair ledgers cover these observed categories:

- Missing empty false branches in two conditional controls; active formula shorthand at display/alignment cell starts; literal amsmath positioning options that had been mistaken for variables; and the exact tableau plural-control suffix.
- Mathematical bold expressions, compact variable products/predicate applications/lambda terms, implicit induction/proof arguments, ordered decimal atoms, numeric structure/language/theory indices, and expansion-generated diagram/proof numerals. Existing registry identities and numeral order are preserved. The supplied XITS tree has no bold face, so the bold Eastern carriers use that same pinned face with the explicitly recorded fontspec FakeBold1.5 setting.
- Finite fixed Latin stems, preserving their spelling and original role/style while the surrounding formula remains native RTL; primed function-name carriers; the generated italic `ext` rule name; complete verbatim code and URL carriers; and exact accented Latin names. The URL fix preserves the original parser and hyperlink target and applies equally to source URLs and BibTeX output.
- Formula/table widths, proof-node wrapping, proof-end placement, and the independently observed modal/Turing/ordinal diagram spacing or direction defects. Hotel room numerals are typed Eastern digits. Three outlined Turing-state labels are replaced at input time by the same typed q/index at their original visual centres, while literal tape0/1 symbols and original vector asset bytes remain intact.
- The ntheorem grouping-brace adapter and the manual-tag companion-reference adapter described above. Generated Arabic reference glue is localized without modifying source prose. The empty generated photo-credit heading is omitted only because no photo is actually included; the original photo-credit mechanism remains available when photo assets are present.

The late inventory of row-break spacing protected spans found 109 spans:107 genuine dimensions and precisely two mathematical bracketed continuations in OLP0286. Only the two false classifications were rematerialized, with inverse certificates. The multiline proof-carrier census found 53 multiline arguments among 2,326 calls; exactly 10 sFmla arguments in OLP0104 required 40 running x/y atoms across 20 lines. A separate complete census found 75 unbraced Intro/Elim calls and 617 braced calls:13 unbraced optional indices,11 already typed and exactly two remaining running i indices in OLP0688. Those two closure-only substitutions preserve source bytes and were followed by fresh reader/closure input-identity checks.

The final prose-name census found exactly two literal C++ occurrences and one separately supplied ++C spelling among all 722 units. The two C++ occurrences receive the existing English LTR text carrier at input time, including their two plus signs. The already correct ++C occurrence and all source bytes remain unchanged. `CPP_PROSE_NAME_SUCCESSOR.json` binds the complete census, exact before/after lines and inverse certificates; the predecessor PDFs, source archive, reports and mechanical receipts are retained with exact readback identities.

Mathematical primes on fixed Latin function names retain the edition's native RTL script placement. The supplied, unchanged named-atom module expressly isolates only the spelling and leaves scripts in the caller's math list. The complete 722-unit census records 28 already external primes and the ten previously normalized internal primes. Thus Add, Mult and Exp retain correctly ordered Latin stems with raised primes on their physical left; this is mathematical script attachment, distinct from punctuation within a prose name such as C++. Fresh final-reader pages 653 and 654 were actually opened for this focused distinction, with exact PDF/PNG/RGB identities in `work_records/classical/native-prime-disposition/NATIVE_PRIME_DISPOSITION.json`. No additional PDF or source change was made for this disposition.

The existing latin-looped/K fallback is explicitly the registry's Arabic label because its requested Unicode scalar is unassigned; this is not a missing-glyph substitution invented by the build. Nested item references such as21/22retain memoir's inherited parent-plus-child reference convention and correct destinations, with the usability limitation recorded. The fixed internal X label of the zero-argument xred/xredone relation macros is preserved. Atom's two arguments remain protected by the supplied explicit alphabet contract. These dispositions are recorded with exact source/configuration/registry identities instead of silently broadening a global conversion rule.

No `hfuzz` or `vfuzz` was raised to hide an overfull box, no missing-glyph warning was suppressed, and no original strict geometric inference tolerance was widened. Actual page review was necessary because several diagram collisions were invisible to the TeX overfull-box log.

## Link repair, assembly and page mapping

Current link admissions bind the exact raw PDF hashes. The original generic inference, preservation checks and unknown-rectangle rejection remain unchanged. The five source-citation author slivers are witnessed by exact current coloured glyph spans. The three valid whole-line URL rectangles retain the original URI/colour/geometry tuples, with current page binding. Any unknown geometry fails instead of being guessed.

The unchanged assembler joins the current reader and closure, converts closure-to-reader remote links into internal destinations, prefixes closure-local destinations, imports the closure outline and checks page-stream/text preservation. The final independent visual certificate additionally compares decoded page rasters; annotation repair alone cannot justify a claim that page content was inspected.

The version 2 unit map is `/workspace/scratch/6fb1d19e6db7/classical_work/output/current-20261130/final-components-cpp-successor-20261130/ALL_UNIT_PAGE_MAP.json` (SHA-256 `0660cbb311c5b2f6ea8cd13c0cc82f56fb68e84f919e5c8da7530fcdfb5eafc4`). It binds exact component PDF hashes/page counts, exact SyncTeX identities, every source/presentation unit identity and deferred exercise ownership through actual named destinations. Deferred exercise start pages are included; continued exercises still require the complete-page review. Changed-unit page ranges are navigation evidence, not semantic approval.

## Cumulative and source archive

The cumulative file is the supplied toolchain's **editable archival aggregate**, not a one-pass TeX master. It contains all 722 ordered presentation bodies and four canonical driver/wrapper ranges, with authoritative inverse lineage. The independent projection validator extracts every range and proves byte equality to the exact canonical sources used by the converged reader/closure build. The current recipe also binds the runtime substitutions and all necessary build implementation files. No unperformed single-job compilation is claimed.

The source ZIP contains the authoritative/presentation trees, the exact MSA comparison dependency, required unchanged styles/assets/bibliography, pinned fonts, original validators, separately named current successor tools and receipts, README, current cumulative file and a complete member manifest. It excludes the original attached archives, obsolete cumulative duplicates, old readers, engine caches and downloaded third-party executables. There are **2,339 archive members**, with no duplicate names; every member was read back byte-for-byte and ZIP CRCs passed. The ordered tree hash excluding only the manifest itself is `39f148dbbe1087d93272882bd9f480d00c89eda2af83e29f0b4bf336f8a77243`.

The actual current portable build was run using the accepted immutable engine snapshots, and all subsequent source/runtime/link/merge stages completed. A separate full cold PDF rebuild from the final ZIP is **not claimed** by this report. The bundle includes the canonical commands and exact dependency requirements so that a cold rebuild can be performed and checked under the same environment; the overall delivery separately records any independently performed cold checks.

## Rebuild environment and command records

Use `build/BUILD_CLASSICAL_PORTABLE_20261130.py` from the extracted source root with a new output directory. The README gives the full cumulative reconstruction command and exact recipe/graph locations. The driver preserves canonical job names, LuaLaTeX flags, BibTeX staging, source-date settings and auxiliary convergence. `OLP_TEX_RUNTIME` selects the staged TeX overlay when reproducing this workspace's environment; an installed compatible TeX distribution is otherwise used.

The original PowerShell entrypoints remain unchanged. Their Windows guard was attempted under PowerShell7.4.19 and honestly rejected the Unix path/Windows Job Object boundary. The explicit POSIX execution successor uses an exclusive advisory flock and process-group cleanup. The cumulative pair commit uses exclusive no-overwrite creation, open-descriptor/path identity checks, exact readbacks, fsync and advisory locking. It does not claim Windows non-delete-sharing protection against arbitrary same-user writers.

Build/validation/packaging commands, timestamps, environment variables, return codes and full log identities are in `work_records/classical/COMMANDS.jsonl`, the per-engine `.run.json` files and the current portable-build command receipts. Dependency URLs, sizes and hashes are in `DOWNLOADED_DEPENDENCIES.json` and `CTAN_DEPENDENCIES.json`. The source ZIP's README and manifest identify the reusable code; intermediate progress and diagnostic records are preserved outside the final source package as appropriate.

## Retained failures, refinements and review limits

The original historical RTL validator requires a v7 fixture while the supplied receipt is v6; the producer/full fixture closure, two imported layout successor modules, 111 historical authority files and the old English checkout were not supplied. Its actual unchanged failure remains in `LEGACY_RTL_GATE_ATTEMPT.log/json`. The current 42-case runtime fixture and production closure prove their own explicitly stated scope. They are not relabelled as a v7 pass.

Other retained failures include missing runtime packages/formats, the old memoir interface, the original Windows guard, initial unconverged/malformed page layouts, a blank paragraph inside an alignment, lazy NFSS wrapper recursion, a measured trailing-space callback mismatch, a supported unbraced fixed-name subscript convention, and failed link-wrapper/aggregate platform attempts. Each was corrected at its actual producer or recorded as a platform/historical boundary; failed logs and predecessor snapshots remain available.

Two suspected visual defects were refuted by closer evidence: the bottom truth-table pair on predecessor reader689 has a real gap, and the enumeration on predecessor reader507 correctly increments1/2/3. The original concerns and refutations remain in the journals. The initial Beth-display identification and the producer attribution for grouped counters were also corrected explicitly. The chronology is retained in `work_records/classical/BUILD_REPORT_PROGRESS_HISTORY.md` and `PROGRESS.md`; their old counts and pending statements are historical, not current release assertions.

Only pages actually opened as legible images are journaled as actual visual review. Candidate image reviews can carry forward only through exact decoded-raster identity. This builder additionally read targeted layout/carrier/reference fixtures and recorded their exact PDF/PNG/RGB identities; that focused work does not substitute for the complete final-page review certificate.

## Final visual acceptance appendix

The final certificate accepts all **1,162 assembled pages**, including the pages carrying all **319 changed source units**. It records 70 actual inspections under the final review plan and 1,092 pages whose decoded pixels exactly match already accepted inspections. Every assembled page was then rendered at 150 dpi and compared with its accepted component pixels. This is AI image review, not a comprehensive human Arabic review.

Certificate: `/workspace/scratch/6fb1d19e6db7/work_records/root/PDF_FINAL_REVIEW.json`. SHA-256 `8d9fa5ab80c625687dd2b52abb84c7bac06cd5ee2e386af0c9d5e3e8c159707a`; 1,272 bytes. Accepted assembled PDF SHA-256: `f07b8e32c953cb027f3938eae0e944811dde01a08c5e727f5d65505c35896e7a`. The certificate and its bound page table remain the authority for the exact page census, reviewer journals and decoded-raster identity.
