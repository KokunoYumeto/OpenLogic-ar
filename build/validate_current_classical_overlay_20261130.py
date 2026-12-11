#!/usr/bin/env python3
"""Replay the original overlay validator through the exact November successor.

No failed raw comparison is erased or newly waived. The historical comparison
is rerun unchanged on an exactly reconstructed temporary predecessor. Current
MSA/Classical raw comparisons remain separately available, including findings.
"""
from pathlib import Path
import argparse
import json
import shutil
import tempfile

import validate_classical_overlay as checker
from classical_source_update_successor_20261130 import load, replay, validate_ledger, ROOT
from five_source_successors_20260909 import require, identity

METADATA = ["BASELINE.json", "BASELINE_CORRECTION_OVERLAY_FULL_20260905.json",
            "FORMAL_REPAIR_DECLARATIONS_FULL_20260905.json", "GENERAL_REVIEW_DECLARATIONS_FULL_20260905.json",
            "STRUCTURAL_REVIEW_DECLARATIONS_FULL_20260905.json", "MATH_TEXT_DECLARATIONS_FULL_20260905.json"]


def validate(repo):
    classical, _, exact_proof = validate_ledger(repo)
    msa, msa_binding = load(repo, ROOT + "/MSA_COMPARISON_SUCCESSOR_LEDGER.json")
    require(msa["schema"] == "openlogic-msa-comparison-source-successor-v1" and
            [r["id"] for r in msa["units"]] == [r["id"] for r in classical["units"]],
            "MSA predecessor projection unit identities differ")
    closure, _ = load(repo, "evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json")
    with tempfile.TemporaryDirectory(prefix="olp-classical-exact-predecessor-") as name:
        prior = Path(name)
        for ledger in (classical, msa):
            for row in ledger["units"]:
                rel = Path(row["path"])
                require(not rel.is_absolute() and ".." not in rel.parts,
                        "unscoped predecessor path")
                raw = (repo / rel).read_bytes()
                before = replay(raw, row, True)
                require(replay(before, row, False) == raw, "predecessor forward replay failed")
                out = prior / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(before)
        for old, transition in zip(closure["units"], msa["units"], strict=True):
            original = old["historical_reconciliation"]["msa"]
            require(transition["predecessor"] == {k: original[k] for k in ("bytes", "sha256")},
                    "reconstructed MSA differs from historical closure identity")
        for name in METADATA:
            out = prior / "evidence/classical" / name
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(repo / "evidence/classical" / name, out)
        root = prior / "evidence/classical"
        baseline, bh = checker.load_baseline(root / METADATA[0])
        corrections, ch = checker.load_baseline_corrections(root / METADATA[1])
        formal, fh = checker.load_formal_repairs(root / METADATA[2])
        general, gh = checker.load_general_reviews(root / METADATA[3])
        structural, sh = checker.load_structural_reviews(root / METADATA[4])
        declarations, dh = checker.load_declarations(root / METADATA[5])
        report = checker.validate(prior, baseline, baseline["units"], declarations,
                                  structural, baseline_corrections=corrections,
                                  baseline_sha256=bh, formal_repairs=formal,
                                  baseline_corrections_sha256=ch, general_reviews=general,
                                  declarations_sha256=dh, formal_repairs_sha256=fh,
                                  structural_reviews_sha256=sh)
        require(report["exit_code"] == 0 and report["selected_units"] == 722 and
                report["effective_source_verified_units"] == 722,
                "original predecessor overlay validator did not pass")
    return {"schema": "openlogic-current-classical-overlay-successor-validation-v1",
            "status": "PASS", "scope": "Original unchanged overlay checks on exact inverse predecessor, plus exact November source successor. This does not assert MSA/Classical prose identity or new semantic translation approval.",
            "current_classical_exact_successor": exact_proof,
            "msa_projection_ledger": msa_binding,
            "original_validator": {"path": "build/validate_classical_overlay.py",
                                   **identity((repo / "build/validate_classical_overlay.py").read_bytes())},
            "original_validator_report": report,
            "current_raw_findings": ROOT + "/CURRENT_RAW_OVERLAY.json",
            "semantic_equivalence_proven": False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = validate(args.repo.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "units": 722,
                      "predecessor_counts": result["original_validator_report"]["counts"]}))


if __name__ == "__main__":
    main()
