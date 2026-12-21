# OpenLogic-ar: Preserved Codex (30 Sep – 2 Oct 2026) and Dec 2026 Local Records

Synchronized to GitHub on 2026-12-21 by Gemini 4 Neon (Google) at extra high effort from local production and working directories so that no verified Arabic review, terminology, or second-pass record remains local-only. Local machine path prefixes were normalized to neutral labels before upload; zero private paths or contact strings remain.

## Purpose and Relationship to `main` and `ar-classical`

- **Active release branches:**
  - Modern Standard Arabic (Western & Machrek digits): branch [`main`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/main) (`c5cfc00518`, release `v2026-12-21.3`, upstream `0c87d6b9`).
  - Classical Arabic (Eastern digits): branch [`ar-classical`](https://github.com/KokunoYumeto/OpenLogic-ar/tree/ar-classical) (`e23ac9a9ba`, release `ar-classical-v2026-12-21`, upstream `0c87d6b9`).
- **What this archive branch preserves (previously local-only, absent from `archive/edition-2026-12` and `preserve/ar-dual-notation-wip-20260926`):**
  1. **`codex-oct2026-review/`**: Codex work (`OpenAI Codex — GPT-6.1 Sol`, reasoning effort `Ultra`, thread `01a06749-ba43`) produced between 30 September and 2 October 2026 after the 30 September GitHub releases:
     - Four `SOL6_SENSES_*_REVIEW_AR.md` review chapters (`FIRST5`, `6_10`, `11_20`, `59_63`) and their four machine-readable JSON recheck ledgers (`SOL6_SENSES_*_RECHECK_*.json`).
     - Updated 2 October 2026 `INDEX_AR.md` and `START_HERE_AR.md` linking those four chapters.
     - `ACCUMULATED_BODY_REPAIRS_20261001.json` (and `OLP0047`, `OLP0623` repair records), `MSA_CLOSURE_MANIFEST_REBIND_20261001_ACCUMULATED_REPAIRS.json`, `EFFECTIVE_BUILD_MANIFEST.json`, `SOURCE_PROFILE_AUDIT.json`, and the six `editable-source-deliverables-20261001-v14-accumulated-repairs/*.graph.json` manifests.
     - **Status of the three 30 Sep – 1 Oct body edits against `main` (`c5cfc005`):**
       - `OLP-0047` (`checking-details.tex`): removed Codex's optional proof expansion `0047-I2` — superseded on `main`, which stripped all carried expansions back to Richard Zach's English.
       - `OLP-0623` (`alonzo-church.tex`): corrected Church's death date (`1 -> 11 August 1995`, already on `main`) and dropped `(أطروحة تشرش)` (`main` keeps English `and Church's Thesis`).
       - `OLP-0718` (`inductive-defs-proofs/introduction.tex`): refined Codex's carried $n$-ary closure wording — superseded on `main`, which restored Richard Zach's unary English definition.
  2. **`dec2026-records/`**: Local-only 20–21 December 2026 surgical second-pass logs (`second_pass_msa/`, `second_pass_classical/`) and the combined 10,935-record Arabic glossary (`combined_glossary/`, compiled by Claude Opus 5.5 at effort xhigh from 15+ historical Arabic registers).
- **Separate open branch note:** Branch `fix/ar-sets-element-grammar` (`fe7d16cc33`, 26 Sep 2026, accusative `عنصرًا` / `ذلك العنصر` in four Sets files) has **not** been merged into `main` (`c5cfc005` retains `!!a{element}` tokens pending R10 token agreement or an explicit editorial decision).

## File Manifest (33 files)

| Path | Bytes | SHA-256 (12 hex) |
|---|---:|---|
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/INDEX_AR.md` | 12,467 | `53db1b50874a` |
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/START_HERE_AR.md` | 95,184 | `cf968fb0a590` |
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/SOL6_SENSES_FIRST5_REVIEW_AR.md` | 26,476 | `333342151fc6` |
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/SOL6_SENSES_6_10_REVIEW_AR.md` | 25,459 | `c6f6706b6596` |
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/SOL6_SENSES_11_20_REVIEW_AR.md` | 42,495 | `79c5f488a79a` |
| `codex-oct2026-review/expert-review/2026-09-26-final-page-review/SOL6_SENSES_59_63_REVIEW_AR.md` | 23,558 | `53500685199b` |
| `codex-oct2026-review/evidence/classical/terminology/SOL6_SENSES_FIRST5_RECHECK_20260930.json` | 211,465 | `731b955d3f94` |
| `codex-oct2026-review/evidence/classical/terminology/SOL6_SENSES_6_10_RECHECK_20261001.json` | 222,415 | `b3b9883892e4` |
| `codex-oct2026-review/evidence/classical/terminology/SOL6_SENSES_11_20_RECHECK_20261001.json` | 393,642 | `e485316d5624` |
| `codex-oct2026-review/evidence/classical/terminology/SOL6_SENSES_59_63_RECHECK_20261002.json` | 167,262 | `b9afe2e75826` |
| `codex-oct2026-review/evidence/classical/repairs/ACCUMULATED_BODY_REPAIRS_20261001.json` | 4,516 | `258e3011e517` |
| `codex-oct2026-review/evidence/classical/repairs/OLP0047_SOURCE_FAITHFULNESS_20260930.json` | 14,296 | `80d1138501a6` |
| `codex-oct2026-review/evidence/classical/repairs/OLP0623_CHURCH_CORRECTIONS_20260930.json` | 22,422 | `ef9bc38ac43c` |
| `codex-oct2026-review/evidence/provenance/openlogic-control/MSA_CLOSURE_MANIFEST_REBIND_20261001_ACCUMULATED_REPAIRS.json` | 10,456 | `23348ba925a7` |
| `codex-oct2026-review/evidence/msa-source-successor-20261001/EFFECTIVE_BUILD_MANIFEST.json` | 954,619 | `6a2739e4e255` |
| `codex-oct2026-review/output/pdf/msa-accumulated-repairs-primary-20261002/SOURCE_PROFILE_AUDIT.json` | 3,135 | `9dd23357d770` |
| `dec2026-records/second_pass_msa/REPAIR.tsv` | 148,027 | `d1265e0902ab` |
| `dec2026-records/second_pass_msa/REMOVED.tsv` | 14,513 | `cfd86c6aab5a` |
| `dec2026-records/second_pass_msa/ENGLISH_FINDINGS.tsv` | 61,820 | `d7a46f2aab46` |
| `dec2026-records/combined_glossary/GLOSSARY_ALL_RECORDS_ar.tsv` | 7,219,109 | `4bd886841ee6` |
| `dec2026-records/combined_glossary/GLOSSARY_READINGS_ar.tsv` | 266,422 | `ce704cc49a1d` |
| `dec2026-records/combined_glossary/GLOSSARY_SOURCES_ar.tsv` | 33,794 | `82bf90849062` |
| `dec2026-records/second_pass_classical/REPAIR.tsv` | 1,531,850 | `f6883e1cc597` |
| `dec2026-records/second_pass_classical/REMOVED.tsv` | 185,855 | `783639deda1f` |
| `dec2026-records/second_pass_classical/NEED_REVERSION.tsv` | 34,461 | `3566b12490e3` |
| `dec2026-records/second_pass_classical/DEVCHECK_CLASSICAL.tsv` | 47,724 | `900ae498a127` |
| `dec2026-records/second_pass_classical/TERM_REGISTER_AUDIT.json` | 155,794 | `28b011443453` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/classical-eastern-rtl-closure-80.graph.json` | 45,227 | `4be780091f65` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/classical-eastern-rtl-reader-642.graph.json` | 318,740 | `e1db5d86407a` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/msa-international-closure-80.graph.json` | 40,307 | `9506f60d6313` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/msa-international-reader-642.graph.json` | 287,824 | `15b1e1e7f1f5` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/msa-machrek-closure-80.graph.json` | 40,437 | `cc3165117ffb` |
| `codex-oct2026-review/evidence/editable-source-deliverables-20261001-v14-accumulated-repairs/msa-machrek-reader-642.graph.json` | 287,954 | `001d091e856d` |
