"""Read-only replay of every admitted Classical source successor.

The materializer retains its independent 722-unit source/audit checks. This
adapter recomputes only the finite transition proofs using the existing source
admission implementations, then reconstructs all expected closure rows.  The
U01--U25 layout batch is normalized against the historical predecessor, rebound
to the committed raw/formal/final validator evidence, and projected backwards
before the older five-source and OLP-0116 replays.  It never derives or writes
the central finalizer outputs or a presentation source tree.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import five_source_successors_20260909 as admission
import validate_classical_overlay as checker


SEMANTIC_ADDITIONS = {
    "additive_editorial_note_authority": admission.NOTE + "#/mathematical_analysis",
    "additive_editorial_note_scope": (
        "The original review remains a historical assessment of the unchanged original prose. "
        "The new marked domain-size clarification has separate source-derived proofs and "
        "choice evidence; its two exact additions are admitted by the five-source successor check."
    ),
}
CORRECTION_FIELDS = ("finding_ids", "rationale", "authority_refs", "metadata_source")
LAYOUT_BATCH_FIELD = "source_local_layout_batch_successor_admission"
FORMAL_REPAIRS = "evidence/classical/FORMAL_REPAIR_DECLARATIONS_FULL_20260905.json"
STATIC_VALIDATION = "evidence/classical/SOURCE_RECONCILIATION_STATIC_VALIDATION_20260905.json"


def exact_json(left, right):
    """Preserve JSON value types (Python equality equates True with 1)."""
    return json.dumps(left, ensure_ascii=False, sort_keys=True, allow_nan=False) == json.dumps(
        right, ensure_ascii=False, sort_keys=True, allow_nan=False
    )


def expected_rows(batch, layout_batch=None, layout_successor_batch=None):
    """Replay every permitted row change; everything else remains exact."""
    rows = copy.deepcopy(batch["predecessor"]["units"])
    by_id = {row["id"]: row for row in rows}
    metadata = {}
    for uid in admission.NFC_UNITS:
        prior = by_id[uid]
        metadata[uid] = {
            **prior["correction"],
            "seed_current_msa_sha256": prior["msa"]["sha256"],
            "seed_current_msa_bytes": prior["msa"]["bytes"],
        }
    rebound = admission.rebind_metadata(batch, metadata)
    for source in batch["sources"]:
        row = by_id[source["unit_id"]]
        row[source["edition"]].update(admission.identity(source["after"]))
        if source["edition"] == "msa":
            row["msa"]["identity_mode"] = "baseline-correction"
    for uid in admission.CHANGED_UNITS:
        row = by_id[uid]
        row["correction"] = {key: rebound[uid][key] for key in CORRECTION_FIELDS}
        row["raw_comparison_sha256"] = batch["report"]["cross_edition_checks"][uid][
            "after_comparison_sha256"
        ]
    by_id["OLP-0014"]["semantic_authority"].update(SEMANTIC_ADDITIONS)
    if layout_batch is not None:
        index = next(index for index, row in enumerate(rows)
                     if row["id"] == layout_admission.UNIT_ID)
        rows[index] = layout_admission.expected_row(layout_batch)
    if layout_successor_batch is not None:
        indices = {row["id"]: index for index, row in enumerate(rows)}
        for entry in layout_successor_batch["entries"]:
            rows[indices[entry["unit_id"]]] = layout_batch_admission.expected_row(
                layout_successor_batch, entry)
    return rows


def validate_replayed_closure(
        closure, batch, layout_batch, preflight, layout_successor_batch=None):
    """Require the complete report and exact replayed records, not hash admission."""
    batch_projected = (
        layout_batch_admission.predecessor_projection(
            layout_successor_batch, closure["units"])
        if layout_successor_batch is not None else copy.deepcopy(closure["units"])
    )
    predecessor_projected = layout_admission.predecessor_projection(
        layout_batch, batch_projected)
    row_check = admission.validate_closure_rows(batch, predecessor_projected)
    layout_row_check = layout_admission.validate_closure_rows(
        layout_batch, batch_projected)
    expected_report = {**batch["report"], "closure_row_check": row_check}
    expected_layout_report = {
        **layout_batch["report"], "closure_row_check": layout_row_check,
    }
    admission.require(exact_json(closure["five_source_successor_admission"], expected_report),
                      "closure successor report differs from exact transition replay")
    admission.require(exact_json(
        closure.get("source_local_layout_successor_admission"), expected_layout_report),
        "OLP-0116 closure successor report differs from exact inverse replay")
    admission.require(exact_json(preflight.get("five_source_successor_admission"), batch["report"]),
                      "acceptance preflight successor proof differs from exact transition replay")
    admission.require(exact_json(
        preflight.get("source_local_layout_successor_admission"), layout_batch["report"]),
        "acceptance preflight OLP-0116 proof differs from exact inverse replay")
    if layout_successor_batch is None:
        admission.require(LAYOUT_BATCH_FIELD not in closure and
                          LAYOUT_BATCH_FIELD not in preflight,
                          "unexpected U01-U25 layout report lacks an exact replay")
    else:
        layout_batch_row_check = layout_batch_admission.validate_closure_rows(
            layout_successor_batch, closure["units"])
        expected_layout_batch_report = {
            **layout_successor_batch["report"],
            "closure_row_check": layout_batch_row_check,
        }
        admission.require(exact_json(
            closure.get(LAYOUT_BATCH_FIELD), expected_layout_batch_report),
            "U01-U25 closure successor report differs from exact replay")
        admission.require(exact_json(
            preflight.get(LAYOUT_BATCH_FIELD), layout_successor_batch["report"]),
            "acceptance preflight U01-U25 proof differs from exact replay")
    expected = expected_rows(batch, layout_batch, layout_successor_batch)
    admission.require(len(closure["units"]) == len(expected) == 722,
                      "successor closure does not contain exactly 722 rows")
    for current, replayed in zip(closure["units"], expected, strict=True):
        admission.require(exact_json(current, replayed),
                          "closure row differs from exact metadata/source replay: " + replayed["id"])
    return expected_report


def _declared_json(repo, identity, expected_path, label):
    """Read one already-declared closure artifact and recheck its exact identity."""
    admission.require(isinstance(identity, dict) and
                      set(identity) == {"path", "sha256", "bytes"} and
                      identity.get("path") == expected_path,
                      label + " identity is malformed")
    value, current = admission.read_json(repo, expected_path)
    admission.require(exact_json(current, identity), label + " identity drifted")
    return value


def _raw_result_from_final(result):
    """Recover the validator's raw comparison fields retained in a final row."""
    raw = copy.deepcopy(result)
    if result.get("formal_repair_applied") is True:
        formal = result.get("formal_repair")
        admission.require(isinstance(formal, dict) and
                          formal.get("validated") is True and
                          isinstance(formal.get("raw_status"), str) and
                          isinstance(formal.get("raw_failures"), list) and
                          isinstance(formal.get("raw_failed_checks"), list),
                          "final static result lacks exact raw formal evidence")
        raw["status"] = formal["raw_status"]
        raw["failures"] = copy.deepcopy(formal["raw_failures"])
    return raw


def bind_layout_successor_batch(repo, closure, predecessor_by_id):
    """Normalize U01--U25 and bind its committed raw/formal/final evidence."""
    layout_successor_batch = layout_batch_admission.normalize(
        repo, checker, predecessor_by_id)
    declared_in_closure = LAYOUT_BATCH_FIELD in closure
    if not layout_successor_batch["entries"]:
        return layout_successor_batch if declared_in_closure else None

    static, _ = admission.read_json(repo, STATIC_VALIDATION)
    static_rows = static.get("units")
    admission.require(isinstance(static_rows, list),
                      "U01-U25 final static-validation rows are missing")
    final_by_id = {
        row.get("id"): row for row in static_rows if isinstance(row, dict)
    }
    required_ids = {entry["unit_id"] for entry in layout_successor_batch["entries"]}
    admission.require(required_ids <= set(final_by_id),
                      "U01-U25 final static-validation result is missing")
    raw_report = {
        "units": [_raw_result_from_final(final_by_id[uid])
                  for uid in sorted(required_ids)]
    }
    layout_successor_batch = layout_batch_admission.bind_raw_results(
        layout_successor_batch, checker, raw_report)

    # Reconstruct the only metadata seeds that the batch adapter permits.  An
    # existing formal repair retains its predecessor authority and rationale;
    # a newly introduced source-local layout repair starts with no seed and is
    # justified by the hash-bound receipt in prepare_formal_metadata().
    formal_seed = {}
    for entry in layout_successor_batch["entries"]:
        if entry["validator_expectation"]["status"] != "flagged":
            continue
        predecessor_formal = entry["predecessor_row"].get("formal_repair")
        if predecessor_formal is not None:
            formal_seed[entry["unit_id"]] = {
                "authority_refs": copy.deepcopy(predecessor_formal["authority_refs"]),
                "rationale": predecessor_formal["rationale"],
            }
    layout_successor_batch, _ = layout_batch_admission.prepare_formal_metadata(
        layout_successor_batch, formal_seed)
    formal = _declared_json(
        repo, closure.get("formal_repairs"), FORMAL_REPAIRS,
        "U01-U25 formal-repair artifact")
    formal_authority = {
        entry["unit_id"]: {"metadata_source": layout_successor_batch["manifest_path"]}
        for entry in layout_successor_batch["entries"]
        if entry["validator_expectation"]["status"] == "flagged"
    }
    layout_successor_batch = layout_batch_admission.bind_formal_records(
        layout_successor_batch, formal, formal_authority)
    return layout_batch_admission.bind_final_results(
        layout_successor_batch, checker, final_by_id)


def validate_successor_closure(repo, closure, baseline, acceptance):
    """Recompute the admitted NFC inverses, note restoration, and proof checks."""
    global layout_admission, layout_batch_admission
    import olp0116_layout_successor_20260921 as layout_admission
    import classical_layout_successor_batch_20260924 as layout_batch_admission
    repo = repo.resolve()
    admission.require(Path(admission.__file__).resolve() == (repo / admission.HELPER).resolve(),
                      "successor implementation is outside the verified repository")
    admission.require(Path(layout_admission.__file__).resolve() ==
                      (repo / layout_admission.HELPER).resolve(),
                      "OLP-0116 successor implementation is outside the verified repository")
    admission.require(Path(layout_batch_admission.__file__).resolve() ==
                      (repo / layout_batch_admission.HELPER).resolve(),
                      "U01-U25 successor implementation is outside the verified repository")
    snapshot = acceptance.get("source_snapshot")
    admission.require(isinstance(snapshot, dict), "acceptance lacks its frozen English snapshot")
    root = snapshot.get("english_root")
    admission.require(isinstance(root, str) and root.strip() and Path(root).is_absolute(),
                      "acceptance frozen English root is malformed")
    english_root = Path(root).resolve()
    admission.require(english_root.is_dir(), "acceptance frozen English root is unavailable")
    preflight = acceptance.get("preflight")
    admission.require(isinstance(preflight, dict), "acceptance lacks its source preflight")
    # normalize already verifies the pinned predecessor inventory and source
    # records, original MP semantic inverses, exactly three NFC changes, exactly
    # two marked notes, frozen English passages, formal comparisons and proofs.
    batch = admission.normalize(repo, english_root, checker, baseline)
    predecessor_by_id = {row["id"]: row for row in batch["predecessor"]["units"]}
    layout_batch = layout_admission.normalize(
        repo, checker, predecessor_by_id[layout_admission.UNIT_ID])
    static, _ = admission.read_json(
        repo, "evidence/classical/SOURCE_RECONCILIATION_STATIC_VALIDATION_20260905.json")
    static_rows = static.get("units")
    admission.require(isinstance(static_rows, list),
                      "closure static-validation rows are missing")
    final_matches = [row for row in static_rows
                     if row.get("id") == layout_admission.UNIT_ID]
    admission.require(len(final_matches) == 1,
                      "closure static validation lacks one OLP-0116 result")
    layout_batch = layout_admission.bind_final_result(
        layout_batch, checker, final_matches[0])
    layout_successor_batch = bind_layout_successor_batch(
        repo, closure, predecessor_by_id)
    frozen = batch["predecessor"]["frozen_baseline"]
    baseline_value, baseline_identity = admission.read_json(repo, frozen["path"], frozen["sha256"])
    admission.require(exact_json(baseline_identity, frozen) and exact_json(baseline, baseline_value),
                      "baseline differs from pinned predecessor identity")
    for identity in batch["report"]["input_artifacts"]:
        admission.require(any(exact_json(identity, current) for current in closure["authority_files"]),
                          "closure authorities omit exact successor input: " + identity["path"])
    helpers = [admission.HELPER, layout_admission.HELPER]
    if layout_successor_batch is not None:
        helpers.append(layout_batch_admission.HELPER)
    for helper in helpers:
        raw = (repo / helper).read_bytes()
        helper_identity = {"path": helper, **admission.identity(raw)}
        admission.require(helper_identity in closure["authority_files"],
                          "closure authorities do not bind successor implementation: " + helper)
    for identity in layout_batch["report"]["input_artifacts"]:
        admission.require(any(exact_json(identity, current) for current in closure["authority_files"]),
                          "closure authorities omit exact OLP-0116 input: " + identity["path"])
    if layout_successor_batch is not None:
        for identity in layout_successor_batch["report"]["input_artifacts"]:
            admission.require(any(exact_json(identity, current)
                                  for current in closure["authority_files"]),
                              "closure authorities omit exact U01-U25 input: " +
                              identity["path"])
    return validate_replayed_closure(
        closure, batch, layout_batch, preflight, layout_successor_batch)
