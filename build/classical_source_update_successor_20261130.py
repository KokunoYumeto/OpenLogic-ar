#!/usr/bin/env python3
"""Exact successor admission for the supplied 30 November Classical edition.

This adds a new, independently replayed transition to the existing successor
mechanism.  It does not recertify historical reviews whose evidence was not
included in the published source bundle.  Every old and new unit identity is
bound, and every changed byte has an exact inverse and forward replay.
"""
from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import json
from pathlib import Path

from five_source_successors_20260909 import exact, identity, require, unique_object

ROOT = "evidence/classical/source-update-20261130"
LEDGER = ROOT + "/ENGLISH_SYNC_SUCCESSOR_LEDGER.json"
CARRIERS = ROOT + "/LOCAL_CARRIER_SUCCESSORS.json"
CLOSURE = "evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json"
BASELINE = "evidence/classical/BASELINE.json"


def load(repo: Path, name: str):
    raw = (repo / name).read_bytes()
    return json.loads(raw, object_pairs_hook=unique_object), {"path": name, **identity(raw)}


def replay(raw: bytes, row: dict, inverse: bool) -> bytes:
    require(exact(raw, row["successor" if inverse else "predecessor"]),
            "source-update input identity differs: " + row["id"])
    parts = []
    cursor = 0
    for edit in row["edits"]:
        start = edit["successor_start" if inverse else "predecessor_start"]
        before = base64.b64decode(edit["after_base64" if inverse else "before_base64"], validate=True)
        after = base64.b64decode(edit["before_base64" if inverse else "after_base64"], validate=True)
        require(type(start) is int and start >= cursor and raw[start:start+len(before)] == before,
                "source-update exact edit differs: " + row["id"])
        parts.extend((raw[cursor:start], after))
        cursor = start + len(before)
    parts.append(raw[cursor:])
    result = b"".join(parts)
    require(exact(result, row["predecessor" if inverse else "successor"]),
            "source-update output identity differs: " + row["id"])
    return result


def validate_ledger(repo: Path) -> tuple[dict, dict, dict]:
    ledger, binding = load(repo, LEDGER)
    require(ledger.get("schema") == "openlogic-classical-source-update-successor-ledger-v1",
            "unsupported source-update ledger")
    units = ledger.get("units")
    require(isinstance(units, list) and [r.get("id") for r in units] ==
            [f"OLP-{n:04d}" for n in range(1, 723)], "source-update unit census differs")
    baseline, _ = load(repo, BASELINE)
    require([r["target_path"] for r in baseline["units"]] == [r["path"] for r in units],
            "source-update ID/path mapping differs from frozen baseline")
    require(len({r["path"] for r in units}) == 722, "duplicate successor source path")
    changed = 0
    for row in units:
        rel = Path(row["path"])
        require(not rel.is_absolute() and ".." not in rel.parts and
                row["path"].startswith("content/"),
                "source-update unscoped path")
        current = (repo / rel).read_bytes()
        prior = replay(current, row, True)
        require(replay(prior, row, False) == current, "source-update forward replay failed")
        require(row["changed"] is (prior != current), "source-update changed flag differs")
        changed += prior != current
    require(changed == ledger["changed_units"] == 319, "source-update changed census differs")
    report = {"schema": "openlogic-classical-source-update-successor-proof-v1",
              "status": "PASS", "ledger": binding, "units": 722,
              "changed_units": changed, "unchanged_units": 722-changed,
              "exact_inverse_reconstructions": 722, "exact_forward_replays": 722,
              "historical_review_status": "carried as background without fault found; not re-proved"}
    return ledger, binding, report


def local_carriers(repo: Path, contracts: dict) -> dict:
    ledger, _, _ = validate_ledger(repo)
    carrier, binding = load(repo, CARRIERS)
    require(carrier.get("schema") == "openlogic-classical-local-carrier-successor-v1",
            "local carrier successor schema differs")
    rows = {r["id"]: r for r in ledger["units"]}
    admissions = []
    require({r["unit_id"] for r in carrier["units"]} == set(contracts),
            "local carrier successor census differs")
    for item in carrier["units"]:
        uid = item["unit_id"]
        row = rows[uid]
        old = item["contract"]
        require(item["predecessor"] == row["predecessor"] and item["successor"] == row["successor"],
                "local carrier source transition differs")
        require(old["source_sha256"].lower() == row["predecessor"]["sha256"] and
                old["source_bytes"] == row["predecessor"]["bytes"],
                "local carrier predecessor contract differs")
        contract = contracts[uid]
        for field in ("definition_slice_sha256", "definition_count", "carrier", "definition_command",
                      "manifest_group", "manifest_ref", "source_path"):
            require(contract[field] == old[field], "local carrier definition contract changed: " + field)
        # Only whole-unit identities change.  The existing parser still checks
        # each exact macro-definition slice against its historical hash.
        contract["source_bytes"] = row["successor"]["bytes"]
        contract["source_sha256"] = row["successor"]["sha256"].upper()
        admissions.append({**old, "source_bytes": contract["source_bytes"],
                           "source_sha256": contract["source_sha256"]})
    return {"schema": carrier["schema"], **binding, "admissions": admissions,
            "historical_admission": carrier["historical_admission"],
            "exact_source_successor_replayed": True}


def validate_closure(repo: Path, closure_path: Path, baseline_path: Path) -> dict:
    ledger, binding, report = validate_ledger(repo)
    closure, closure_binding = load(repo, CLOSURE)
    require(closure_path.resolve() == (repo / CLOSURE).resolve(), "noncanonical successor closure")
    require(baseline_path.resolve() == (repo / BASELINE).resolve(), "noncanonical successor baseline")
    require(closure.get("schema") == "openlogic-classical-source-closure-manifest-v1" and
            closure.get("status") == "PASS" and closure.get("total_units") == 722,
            "source-update closure is not a passing 722-unit closure")
    admission = closure.get("source_update_successor_admission")
    require(admission == report, "source-update closure differs from freshly replayed proof")
    require(closure["frozen_baseline"] == {"path": BASELINE, **identity(baseline_path.read_bytes())},
            "source-update baseline binding differs")
    require(len(closure["units"]) == 722, "source-update closure unit count differs")
    snapshot = []
    for row, transition in zip(closure["units"], ledger["units"], strict=True):
        require(row["id"] == transition["id"] and row["source_path"] == transition["source_path"],
                "source-update closure row mapping differs")
        require(row["classical"] == {"path": transition["path"], **transition["successor"]},
                "source-update closure source identity differs")
        require(row["source_update_predecessor"] == transition["predecessor"],
                "source-update closure predecessor differs")
        snapshot.append({"id": row["id"], "classical": row["classical"]})
    snapshot_hash = hashlib.sha256(json.dumps(snapshot,ensure_ascii=False,sort_keys=True,
                                               separators=(",", ":")).encode()).hexdigest()
    require(closure["source_snapshot_sha256"] == snapshot_hash, "source-update snapshot identity differs")
    audit_path = ROOT + "/SOURCE_SUCCESSOR_VALIDATION.json"
    audit, audit_binding = load(repo, audit_path)
    require(audit == report, "committed source-update audit differs from exact replay")
    return {**closure_binding, "schema": closure["schema"], "release_id": closure["release_id"],
            "source_snapshot_sha256": snapshot_hash, "audit": audit_binding}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--write-proof", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    _, _, proof = validate_ledger(repo)
    if args.write_proof:
        (repo / ROOT / "SOURCE_SUCCESSOR_VALIDATION.json").write_text(
            json.dumps(proof,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(proof,ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
