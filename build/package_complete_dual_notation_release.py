#!/usr/bin/env python3
"""Inventory, package, and verify the complete three-edition Arabic release.

The inventory/package split is deliberate. ``inventory`` may be run only after
the three final PDFs and their QA receipts exist. It binds every input by size
and SHA-256 in a release specification. ``package`` refuses any drift from that
specification, so an older PDF in a familiar output directory cannot silently
enter the release.

No TeX engine is launched here. Publication is also out of scope: this script
only creates deterministic, locally verified release assets and metadata.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import zipfile
from dataclasses import dataclass
from datetime import date
from pathlib import Path, PurePosixPath
from typing import Any, Iterable, Iterator, Mapping, Sequence


SPEC_SCHEMA = "openlogic-arabic-three-edition-release-input-v1"
RECEIPT_SCHEMA = "openlogic-arabic-three-edition-packaging-v2"
CONCEPT_DOI = "10.5281/zenodo.21921850"
REPOSITORY_URL = "https://github.com/KokunoYumeto/OpenLogic-ar"
FIXED_ZIP_TIME = (1980, 1, 1, 0, 0, 0)

ROLE_ORDER = ("msa-international", "msa-machrek", "classical-eastern-rtl")
READER_FILENAMES = {
    "msa-international": (
        "00_OPENLOGIC_ar_COMPLETE_722_UNIT_READER_MSA_"
        "INTERNATIONAL_NOTATION_OLP-0722.pdf"
    ),
    "msa-machrek": (
        "01_OPENLOGIC_ar_COMPLETE_722_UNIT_READER_MSA_"
        "MACHREK_NOTATION_OLP-0722.pdf"
    ),
    "classical-eastern-rtl": (
        "02_OPENLOGIC_ar_COMPLETE_722_UNIT_READER_CLASSICAL_"
        "EASTERN_ARABIC_RTL_NOTATION_OLP-0722.pdf"
    ),
}
PRINCIPAL_REVIEW_FILENAME = (
    "03_OPENLOGIC_ar_EXPERT_TERMINOLOGY_REVIEW_START_HERE_OLP-0722.md"
)
TERMINOLOGY_ZIP_FILENAME = (
    "04_OPENLOGIC_ar_EXPERT_TERMINOLOGY_REVIEW_COMPLETE_OLP-0722.zip"
)
SOURCE_ZIP_FILENAME = (
    "05_OPENLOGIC_ar_COMPLETE_THREE_EDITION_EDITABLE_"
    "SOURCES_AND_EVIDENCE_OLP-0722.zip"
)
MANIFEST_FILENAME = (
    "06_OPENLOGIC_ar_COMPLETE_THREE_EDITION_SHA256_OLP-0722.txt"
)
RECEIPT_FILENAME = (
    "07_OPENLOGIC_ar_COMPLETE_THREE_EDITION_PACKAGING_RECEIPT_OLP-0722.json"
)

SOURCE_ROOT_FILES = (
    ".gitattributes",
    ".gitignore",
    "LICENSE.md",
)
SOURCE_TREE_ROOTS = (
    "00_control",
    "source",
    "build",
    "evidence/canon",
    "evidence/classical",
    "evidence/final-qa",
    "evidence/inventories",
    "evidence/notation",
    "evidence/publication",
    "evidence/provenance/locale-ar",
    "evidence/provenance/openlogic-control",
    "evidence/provenance/rtl-link-rect-repair",
)
GENERATED_ARCHIVE_FILES = (
    ".zenodo.json",
    "CITATION.cff",
    "README.md",
    "RELEASE_NOTES_COMPLETE_THREE_EDITIONS.md",
)

TERMINOLOGY_REQUIRED_FILES = (
    "README.md",
    "EXPERT_REVIEW_START_HERE.md",
    "EXPERT_REVIEW_PRIORITY_ONLY.md",
    "EXPERT_REVIEW_INDEX.md",
    "EXPERT_REVIEW_INDEX.json",
    "EXPERT_REVIEW_OCCURRENCES.csv",
    "reviewer-index/README.md",
)

TEXT_SUFFIXES = {
    ".bib",
    ".bst",
    ".cff",
    ".csv",
    ".html",
    ".json",
    ".jsonl",
    ".md",
    ".ps1",
    ".py",
    ".sty",
    ".tex",
    ".tsv",
    ".txt",
    ".xml",
    ".yaml",
    ".yml",
}
FORBIDDEN_PUBLIC_PATTERNS = (
    (
        "Windows user-profile path",
        re.compile(rb"[A-Za-z]:[/\\]+Users[/\\]+[^/\\\r\n]+", re.IGNORECASE),
    ),
    ("GitHub classic token", re.compile(rb"ghp_[A-Za-z0-9]{20,}")),
    ("GitHub fine-grained token", re.compile(rb"github_pat_[A-Za-z0-9_]{20,}")),
    (
        "credential-valued authorization field",
        re.compile(
            rb"(?:access[_-]?token|authorization)[\"']?\s*[:=]\s*[\"']?"
            rb"[A-Za-z0-9._~-]{20,}",
            re.IGNORECASE,
        ),
    ),
    (
        "private key material",
        re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ),
)

VERSION_RE = re.compile(r"^OLP-0722-COMPLETE-THREE-EDITION-R3-(\d{8})$")
TAG_RE = re.compile(r"^ar-olp-0722-complete-three-edition-r3-(\d{8})$")
SHA256_RE = re.compile(r"^[0-9A-F]{64}$")
MINIMUM_READER_BYTES = 100_000
FORBIDDEN_HISTORICAL_READER_PREFIXES = (
    "output/pdf/complete-722-functionsfixed-r3/",
    "output/pdf/complete-722-localized-r3/",
    "output/pdf/complete-722-localized-r3-replay/",
    "output/pdf/complete-722-nohash-r2/",
    "output/pdf/complete-722-nohash-r2-replay/",
    "output/pdf/complete-722-provenance-r3/",
    "output/pdf/complete-722-provenance-r3-replay/",
    "output/pdf/complete-722-r3-final/",
    "output/pdf/complete-722-r3-final-olsiz/",
    "output/pdf/complete-722-v1/",
    "output/pdf/dual-notation-v2/",
    "output/pdf/dual-notation-v3/",
    "output/pdf/dual-notation-v4/",
    "output/pdf/dual-notation-v5-replay/",
)


class ReleaseError(RuntimeError):
    """A fail-closed release-input or packaging error."""


@dataclass(frozen=True)
class ArchiveMember:
    archive_name: str
    source: Path | None = None
    data: bytes | None = None

    def __post_init__(self) -> None:
        if (self.source is None) == (self.data is None):
            raise ValueError("an archive member must have exactly one byte source")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def canonical_json_bytes(payload: Any) -> bytes:
    return (
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")


def normalize_relative(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ReleaseError(f"{label} must be a non-empty repository-relative path")
    candidate = value.replace("\\", "/")
    if re.match(r"^[A-Za-z]:", candidate):
        raise ReleaseError(f"{label} must not contain a drive-qualified path")
    pure = PurePosixPath(candidate)
    if pure.is_absolute() or not pure.parts or any(
        part in ("", ".", "..") for part in pure.parts
    ):
        raise ReleaseError(f"{label} is not a safe repository-relative path: {value!r}")
    return pure.as_posix()


def resolve_repo_path(repo: Path, relative: str, label: str) -> Path:
    normalized = normalize_relative(relative, label)
    path = (repo / Path(*PurePosixPath(normalized).parts)).resolve()
    try:
        path.relative_to(repo)
    except ValueError as error:
        raise ReleaseError(f"{label} resolves outside the repository") from error
    if not path.is_file():
        raise ReleaseError(f"{label} is missing or is not a file: {normalized}")
    return path


def relative_to_repo(repo: Path, path: Path, label: str) -> str:
    resolved = path.resolve()
    try:
        relative = resolved.relative_to(repo)
    except ValueError as error:
        raise ReleaseError(f"{label} must be inside the repository: {path}") from error
    return normalize_relative(relative.as_posix(), label)


def descriptor(repo: Path, relative: str, label: str) -> dict[str, Any]:
    normalized = normalize_relative(relative, label)
    path = resolve_repo_path(repo, normalized, label)
    return {
        "source": normalized,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


def validate_final_reader_source(relative: str, label: str) -> str:
    normalized = normalize_relative(relative, label)
    if not normalized.startswith("output/pdf/"):
        raise ReleaseError(f"{label} must come from a repository output/pdf build root")
    if any(
        normalized.startswith(prefix)
        for prefix in FORBIDDEN_HISTORICAL_READER_PREFIXES
    ):
        raise ReleaseError(f"{label} points at an explicitly stale historical build root")
    return normalized


def _excluded_source_path(relative: PurePosixPath) -> bool:
    if "__pycache__" in relative.parts:
        return True
    name = relative.name
    lower = name.lower()
    return (
        lower.endswith((".pyc", ".pyo", ".tmp", ".bak"))
        or name == ".DS_Store"
        or name.endswith("~")
    )


def collect_source_files(
    repo: Path,
    exact_files: Iterable[str] = (),
    excluded_files: Iterable[str] = (),
) -> list[str]:
    excluded = {
        normalize_relative(path, "excluded source file") for path in excluded_files
    }
    selected: set[str] = set()
    for relative in SOURCE_ROOT_FILES:
        resolve_repo_path(repo, relative, f"required source root file {relative}")
        selected.add(relative)
    for relative in SOURCE_TREE_ROOTS:
        root = (repo / relative).resolve()
        if not root.is_dir():
            raise ReleaseError(f"required source/evidence tree is missing: {relative}")
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            rel = PurePosixPath(path.relative_to(repo).as_posix())
            if _excluded_source_path(rel):
                continue
            selected.add(rel.as_posix())
    for relative in exact_files:
        normalized = normalize_relative(relative, "exact evidence file")
        resolve_repo_path(repo, normalized, "exact evidence file")
        selected.add(normalized)
    selected.difference_update(excluded)
    return sorted(selected)


def inventory(repo: Path, relative_paths: Sequence[str]) -> dict[str, Any]:
    digest = hashlib.sha256()
    total_bytes = 0
    for relative in relative_paths:
        path = resolve_repo_path(repo, relative, "inventory member")
        size = path.stat().st_size
        checksum = sha256(path)
        digest.update(f"{checksum}  {size}  {relative}\n".encode("utf-8"))
        total_bytes += size
    return {
        "files": len(relative_paths),
        "bytes": total_bytes,
        "tree_sha256": digest.hexdigest().upper(),
    }


def selected_tree_files(repo: Path, root_relative: str) -> list[str]:
    normalized = normalize_relative(root_relative, "tree root")
    root = (repo / Path(*PurePosixPath(normalized).parts)).resolve()
    try:
        root.relative_to(repo)
    except ValueError as error:
        raise ReleaseError("tree root resolves outside the repository") from error
    if not root.is_dir():
        raise ReleaseError(f"tree root is missing: {normalized}")
    files: list[str] = []
    for path in root.rglob("*"):
        if path.is_file():
            rel_under_root = PurePosixPath(path.relative_to(root).as_posix())
            if not _excluded_source_path(rel_under_root):
                files.append(rel_under_root.as_posix())
    return sorted(files)


def tree_inventory(
    repo: Path, root_relative: str, files: Sequence[str]
) -> dict[str, Any]:
    root = (repo / Path(*PurePosixPath(root_relative).parts)).resolve()
    digest = hashlib.sha256()
    total_bytes = 0
    for relative in files:
        path = (root / Path(*PurePosixPath(relative).parts)).resolve()
        try:
            path.relative_to(root)
        except ValueError as error:
            raise ReleaseError("terminology member resolves outside its tree") from error
        if not path.is_file():
            raise ReleaseError(f"terminology member is missing: {relative}")
        size = path.stat().st_size
        checksum = sha256(path)
        digest.update(f"{checksum}  {size}  {relative}\n".encode("utf-8"))
        total_bytes += size
    return {
        "files": len(files),
        "bytes": total_bytes,
        "tree_sha256": digest.hexdigest().upper(),
    }


def _read_json(path: Path, label: str) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ReleaseError(f"{label} is not valid UTF-8 JSON: {path.name}") from error


def _iter_strings(value: Any) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, Mapping):
        for key, child in value.items():
            yield str(key)
            yield from _iter_strings(child)
    elif isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
        for child in value:
            yield from _iter_strings(child)


def _iter_integers(value: Any) -> Iterator[int]:
    if isinstance(value, int) and not isinstance(value, bool):
        yield value
    elif isinstance(value, Mapping):
        for child in value.values():
            yield from _iter_integers(child)
    elif isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
        for child in value:
            yield from _iter_integers(child)


def validate_pass_receipt(
    path: Path,
    label: str,
    required_hashes: Iterable[str],
    required_integers: Iterable[int] = (),
) -> None:
    payload = _read_json(path, label)
    if not isinstance(payload, dict) or str(payload.get("status", "")).upper() != "PASS":
        raise ReleaseError(f"{label} must have top-level status PASS")
    searchable = "\n".join(_iter_strings(payload)).upper()
    missing = [
        checksum for checksum in required_hashes if checksum.upper() not in searchable
    ]
    if missing:
        raise ReleaseError(
            f"{label} does not bind {len(missing)} required artifact SHA-256 value(s)"
        )
    recorded_integers = set(_iter_integers(payload))
    missing_integers = [
        value for value in required_integers if value not in recorded_integers
    ]
    if missing_integers:
        raise ReleaseError(
            f"{label} does not bind {len(missing_integers)} required integer value(s)"
        )


def validate_reader_pdf(path: Path, label: str) -> None:
    if path.suffix.lower() != ".pdf" or path.stat().st_size < MINIMUM_READER_BYTES:
        raise ReleaseError(
            f"{label} is not a plausible final reader PDF "
            f"({MINIMUM_READER_BYTES} byte minimum)"
        )
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ReleaseError(f"{label} lacks a PDF header")
        stream.seek(max(0, path.stat().st_size - 4096))
        if b"%%EOF" not in stream.read():
            raise ReleaseError(f"{label} lacks a terminal PDF EOF marker")


def validate_terminology_surface(repo: Path, root_relative: str) -> dict[str, Any]:
    normalized_root = normalize_relative(root_relative, "terminology root")
    root = (repo / Path(*PurePosixPath(normalized_root).parts)).resolve()
    if not root.is_dir():
        raise ReleaseError(f"terminology root is missing: {normalized_root}")
    for relative in TERMINOLOGY_REQUIRED_FILES:
        path = root / Path(*PurePosixPath(relative).parts)
        if not path.is_file() or path.stat().st_size == 0:
            raise ReleaseError(
                f"required terminology surface is missing or empty: {relative}"
            )

    principal = (root / "EXPERT_REVIEW_START_HERE.md").read_text(encoding="utf-8")
    for marker in ("Where / الموضع", "Check:", "OLP-"):
        if marker not in principal:
            raise ReleaseError(
                "principal terminology index lacks required human-review marker: "
                + marker
            )

    csv_bytes = (root / "EXPERT_REVIEW_OCCURRENCES.csv").read_bytes()
    if not csv_bytes.startswith(b"\xef\xbb\xbf"):
        raise ReleaseError("terminology occurrence CSV must be UTF-8 with BOM")
    csv_header = csv_bytes.decode("utf-8-sig").splitlines()[0]
    for marker in (
        "Unit ID / title",
        "Source file + line + link",
        "Please double-check",
    ):
        if marker not in csv_header:
            raise ReleaseError(f"terminology occurrence CSV lacks column: {marker}")

    machine = _read_json(
        root / "EXPERT_REVIEW_INDEX.json", "terminology machine index"
    )
    if not isinstance(machine, dict) or not isinstance(machine.get("decisions"), list):
        raise ReleaseError("terminology machine index lacks a decisions array")
    if not machine["decisions"]:
        raise ReleaseError("terminology machine index contains no decisions")
    baseline = machine.get("baseline")
    if not isinstance(baseline, dict) or baseline.get("unit_count") != 722:
        raise ReleaseError(
            "terminology machine index is not bound to the 722-unit corpus"
        )

    shard_root = root / "reviewer-index"
    priority = sorted(shard_root.glob("priority-*.md"))
    complete = sorted(shard_root.glob("complete-*.md"))
    if not priority or not complete:
        raise ReleaseError("terminology reviewer shards are incomplete")
    for path in complete:
        if "PLEASE DOUBLE-CHECK" not in path.read_text(encoding="utf-8"):
            raise ReleaseError(
                "complete reviewer shard lacks the double-check prompt: " + path.name
            )

    files = selected_tree_files(repo, normalized_root)
    result = tree_inventory(repo, normalized_root, files)
    result.update(
        {
            "source_root": normalized_root,
            "principal": "EXPERT_REVIEW_START_HERE.md",
            "machine_json": "EXPERT_REVIEW_INDEX.json",
            "occurrences_csv": "EXPERT_REVIEW_OCCURRENCES.csv",
            "shards_dir": "reviewer-index",
            "priority_shards": len(priority),
            "complete_shards": len(complete),
        }
    )
    return result


def _parse_release_identity(
    version: str, tag: str, publication_date: str
) -> None:
    version_match = VERSION_RE.fullmatch(version)
    tag_match = TAG_RE.fullmatch(tag)
    if version_match is None:
        raise ReleaseError(
            "version must match OLP-0722-COMPLETE-THREE-EDITION-R3-YYYYMMDD"
        )
    if tag_match is None:
        raise ReleaseError(
            "release tag must match "
            "ar-olp-0722-complete-three-edition-r3-YYYYMMDD"
        )
    try:
        parsed_date = date.fromisoformat(publication_date)
    except ValueError as error:
        raise ReleaseError("publication date must be a valid ISO date") from error
    stamp = parsed_date.strftime("%Y%m%d")
    if version_match.group(1) != stamp or tag_match.group(1) != stamp:
        raise ReleaseError("version, release tag, and publication date disagree")


def _validate_descriptor(entry: Any, label: str) -> None:
    if not isinstance(entry, dict):
        raise ReleaseError(f"{label} must be an object")
    for key in ("source", "bytes", "sha256"):
        if key not in entry:
            raise ReleaseError(f"{label} lacks {key}")
    normalize_relative(entry["source"], f"{label}.source")
    if not isinstance(entry["bytes"], int) or entry["bytes"] <= 0:
        raise ReleaseError(f"{label}.bytes must be a positive integer")
    if not isinstance(entry["sha256"], str) or not SHA256_RE.fullmatch(
        entry["sha256"]
    ):
        raise ReleaseError(
            f"{label}.sha256 must be 64 uppercase hexadecimal digits"
        )


def _verify_descriptor(
    repo: Path, entry: Mapping[str, Any], label: str
) -> Path:
    _validate_descriptor(entry, label)
    path = resolve_repo_path(repo, str(entry["source"]), f"{label}.source")
    if path.stat().st_size != entry["bytes"] or sha256(path) != entry["sha256"]:
        raise ReleaseError(f"{label} bytes changed after release inventory")
    return path


def build_release_spec(
    *,
    repo: Path,
    version: str,
    release_tag: str,
    publication_date: str,
    source_identity: str,
    reader_sources: Mapping[str, str],
    reader_pages: Mapping[str, int],
    reader_qa_sources: Mapping[str, str],
    terminology_root: str,
    terminology_qa_source: str,
    additional_evidence_sources: Sequence[str],
    excluded_source_files: Sequence[str],
) -> dict[str, Any]:
    _parse_release_identity(version, release_tag, publication_date)
    if not source_identity or len(source_identity) > 200 or any(
        character in source_identity for character in "\r\n"
    ):
        raise ReleaseError("source identity must be a short, single-line value")

    readers: list[dict[str, Any]] = []
    reader_hashes: list[str] = []
    for role in ROLE_ORDER:
        if role not in reader_sources or role not in reader_qa_sources:
            raise ReleaseError(f"missing source or QA receipt for reader role {role}")
        pages = reader_pages.get(role)
        if not isinstance(pages, int) or pages <= 0:
            raise ReleaseError(f"page count for {role} must be a positive integer")
        reader_source = validate_final_reader_source(
            reader_sources[role], f"{role} reader"
        )
        reader = descriptor(repo, reader_source, f"{role} reader")
        reader.update(
            {
                "role": role,
                "release_filename": READER_FILENAMES[role],
                "pages": pages,
                "qa_receipt": descriptor(
                    repo, reader_qa_sources[role], f"{role} QA receipt"
                ),
            }
        )
        validate_reader_pdf(
            resolve_repo_path(repo, reader["source"], f"{role} reader"), role
        )
        validate_pass_receipt(
            resolve_repo_path(
                repo,
                reader["qa_receipt"]["source"],
                f"{role} QA receipt",
            ),
            f"{role} QA receipt",
            [reader["sha256"]],
            [pages],
        )
        reader_hashes.append(reader["sha256"])
        readers.append(reader)

    if len({reader["source"] for reader in readers}) != 3 or len(
        {reader["sha256"] for reader in readers}
    ) != 3:
        raise ReleaseError("the three reader roles must bind three distinct PDF files")

    terminology = validate_terminology_surface(repo, terminology_root)
    terminology_root_path = (
        repo / Path(*PurePosixPath(terminology["source_root"]).parts)
    ).resolve()
    terminology_surface_hashes = [
        sha256(terminology_root_path / terminology["principal"]),
        sha256(terminology_root_path / terminology["machine_json"]),
        sha256(terminology_root_path / terminology["occurrences_csv"]),
    ]
    terminology["qa_receipt"] = descriptor(
        repo, terminology_qa_source, "terminology page-binding QA receipt"
    )
    validate_pass_receipt(
        resolve_repo_path(
            repo,
            terminology["qa_receipt"]["source"],
            "terminology page-binding QA receipt",
        ),
        "terminology page-binding QA receipt",
        terminology_surface_hashes + reader_hashes,
    )

    additional_evidence = [
        descriptor(repo, path, f"additional evidence {index}")
        for index, path in enumerate(additional_evidence_sources, start=1)
    ]
    exact_evidence = [
        reader["qa_receipt"]["source"] for reader in readers
    ] + [terminology["qa_receipt"]["source"]] + [
        item["source"] for item in additional_evidence
    ]
    source_files = collect_source_files(
        repo,
        exact_files=exact_evidence,
        excluded_files=excluded_source_files,
    )
    source_snapshot = inventory(repo, source_files)

    return {
        "schema": SPEC_SCHEMA,
        "version": version,
        "release_tag": release_tag,
        "publication_date": publication_date,
        "concept_doi": CONCEPT_DOI,
        "repository_url": REPOSITORY_URL,
        "source_identity": source_identity,
        "readers": readers,
        "terminology": terminology,
        "additional_evidence": additional_evidence,
        "source_snapshot": source_snapshot,
    }


def validate_spec_structure(spec: Any) -> dict[str, Any]:
    if not isinstance(spec, dict) or spec.get("schema") != SPEC_SCHEMA:
        raise ReleaseError(f"release specification schema must be {SPEC_SCHEMA}")
    for key in (
        "version",
        "release_tag",
        "publication_date",
        "concept_doi",
        "repository_url",
        "source_identity",
        "readers",
        "terminology",
        "additional_evidence",
        "source_snapshot",
    ):
        if key not in spec:
            raise ReleaseError(f"release specification lacks {key}")
    _parse_release_identity(
        spec["version"], spec["release_tag"], spec["publication_date"]
    )
    if spec["concept_doi"] != CONCEPT_DOI or spec["repository_url"] != REPOSITORY_URL:
        raise ReleaseError(
            "release specification points outside the established public lineage"
        )
    if not isinstance(spec["readers"], list) or len(spec["readers"]) != 3:
        raise ReleaseError("release specification must contain exactly three readers")
    if [reader.get("role") for reader in spec["readers"]] != list(ROLE_ORDER):
        raise ReleaseError(
            "reader roles/order differ from the canonical three-edition order"
        )
    for reader in spec["readers"]:
        role = reader["role"]
        _validate_descriptor(reader, f"{role} reader")
        validate_final_reader_source(reader["source"], f"{role} reader")
        _validate_descriptor(reader.get("qa_receipt"), f"{role} QA receipt")
        if reader.get("release_filename") != READER_FILENAMES[role]:
            raise ReleaseError(f"release filename for {role} is not canonical")
        if not isinstance(reader.get("pages"), int) or reader["pages"] <= 0:
            raise ReleaseError(f"page count for {role} is invalid")
    if len({reader["source"] for reader in spec["readers"]}) != 3 or len(
        {reader["sha256"] for reader in spec["readers"]}
    ) != 3:
        raise ReleaseError("the three reader roles must bind three distinct PDF files")
    terminology = spec["terminology"]
    if not isinstance(terminology, dict):
        raise ReleaseError("terminology specification must be an object")
    for key in (
        "source_root",
        "files",
        "bytes",
        "tree_sha256",
        "principal",
        "machine_json",
        "occurrences_csv",
        "shards_dir",
        "priority_shards",
        "complete_shards",
        "qa_receipt",
    ):
        if key not in terminology:
            raise ReleaseError(f"terminology specification lacks {key}")
    normalize_relative(terminology["source_root"], "terminology.source_root")
    if not SHA256_RE.fullmatch(str(terminology["tree_sha256"])):
        raise ReleaseError("terminology tree SHA-256 is invalid")
    _validate_descriptor(terminology["qa_receipt"], "terminology QA receipt")
    if not isinstance(spec["additional_evidence"], list):
        raise ReleaseError("additional_evidence must be a list")
    for index, evidence in enumerate(spec["additional_evidence"]):
        _validate_descriptor(evidence, f"additional evidence {index}")
    snapshot = spec["source_snapshot"]
    if not isinstance(snapshot, dict) or not SHA256_RE.fullmatch(
        str(snapshot.get("tree_sha256", ""))
    ):
        raise ReleaseError("source snapshot is missing a valid tree SHA-256")
    return spec


def verify_release_inputs(
    repo: Path,
    spec: dict[str, Any],
    excluded_source_files: Sequence[str],
) -> tuple[list[str], list[str]]:
    reader_hashes: list[str] = []
    exact_evidence: list[str] = []
    for reader in spec["readers"]:
        role = reader["role"]
        reader_path = _verify_descriptor(repo, reader, f"{role} reader")
        validate_reader_pdf(reader_path, role)
        qa_path = _verify_descriptor(
            repo, reader["qa_receipt"], f"{role} QA receipt"
        )
        validate_pass_receipt(
            qa_path,
            f"{role} QA receipt",
            [reader["sha256"]],
            [reader["pages"]],
        )
        reader_hashes.append(reader["sha256"])
        exact_evidence.append(reader["qa_receipt"]["source"])

    current_terminology = validate_terminology_surface(
        repo, spec["terminology"]["source_root"]
    )
    for key in (
        "files",
        "bytes",
        "tree_sha256",
        "principal",
        "machine_json",
        "occurrences_csv",
        "shards_dir",
        "priority_shards",
        "complete_shards",
    ):
        if current_terminology[key] != spec["terminology"][key]:
            raise ReleaseError(f"terminology tree changed after inventory ({key})")
    terminology_root = (
        repo / Path(*PurePosixPath(current_terminology["source_root"]).parts)
    ).resolve()
    term_hashes = [
        sha256(terminology_root / current_terminology["principal"]),
        sha256(terminology_root / current_terminology["machine_json"]),
        sha256(terminology_root / current_terminology["occurrences_csv"]),
    ]
    term_qa_path = _verify_descriptor(
        repo, spec["terminology"]["qa_receipt"], "terminology QA receipt"
    )
    validate_pass_receipt(
        term_qa_path,
        "terminology QA receipt",
        term_hashes + reader_hashes,
    )
    exact_evidence.append(spec["terminology"]["qa_receipt"]["source"])

    for index, evidence in enumerate(spec["additional_evidence"]):
        _verify_descriptor(repo, evidence, f"additional evidence {index}")
        exact_evidence.append(evidence["source"])

    source_files = collect_source_files(
        repo,
        exact_files=exact_evidence,
        excluded_files=excluded_source_files,
    )
    if inventory(repo, source_files) != spec["source_snapshot"]:
        raise ReleaseError("source/evidence snapshot changed after inventory")
    return source_files, selected_tree_files(
        repo, current_terminology["source_root"]
    )


def _iter_file_chunks(
    path: Path, block_size: int = 1024 * 1024
) -> Iterator[bytes]:
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(block_size), b""):
            yield block


def _scan_chunks(chunks: Iterable[bytes], label: str) -> None:
    carry = b""
    for block in chunks:
        sample = carry + block
        for description, pattern in FORBIDDEN_PUBLIC_PATTERNS:
            if pattern.search(sample):
                raise ReleaseError(
                    f"public-byte scan found {description} in {label}"
                )
        carry = sample[-512:]


def scan_public_file(path: Path, label: str) -> None:
    if path.suffix.lower() in TEXT_SUFFIXES or path.name == ".zenodo.json":
        _scan_chunks(_iter_file_chunks(path), label)


def scan_public_bytes(data: bytes, label: str) -> None:
    _scan_chunks((data,), label)


def zip_info(name: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, FIXED_ZIP_TIME)
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    return info


def write_zip(output: Path, members: Sequence[ArchiveMember]) -> None:
    if output.exists():
        raise ReleaseError(f"refusing to overwrite release ZIP: {output.name}")
    names = [member.archive_name for member in members]
    if names != sorted(names) or len(names) != len(set(names)):
        raise ReleaseError("ZIP member names must be unique and sorted")
    with zipfile.ZipFile(
        output,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
        strict_timestamps=True,
    ) as archive:
        for member in members:
            info = zip_info(member.archive_name)
            if member.data is not None:
                archive.writestr(info, member.data)
                continue
            assert member.source is not None
            with archive.open(info, "w") as target:
                for block in _iter_file_chunks(member.source):
                    target.write(block)


def verify_zip(output: Path, expected_names: Sequence[str]) -> dict[str, Any]:
    with zipfile.ZipFile(output, "r") as archive:
        names = archive.namelist()
        if names != list(expected_names):
            raise ReleaseError(f"ZIP inventory/order mismatch: {output.name}")
        if len(names) != len(set(names)):
            raise ReleaseError(f"ZIP contains duplicate names: {output.name}")
        for name in names:
            pure = PurePosixPath(name)
            if pure.is_absolute() or ".." in pure.parts or "\\" in name:
                raise ReleaseError(f"unsafe ZIP member path: {name}")
        bad_crc = archive.testzip()
        if bad_crc is not None:
            raise ReleaseError(f"ZIP CRC failure in {bad_crc}")
    return {
        "members": len(expected_names),
        "crc_test_passed": True,
        "safe_relative_paths": True,
        "member_order_deterministic": True,
    }


def _asset(path: Path) -> dict[str, Any]:
    return {
        "file": path.name,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


def _yaml_quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def render_metadata(spec: Mapping[str, Any]) -> dict[str, bytes]:
    tag = spec["release_tag"]
    version = spec["version"]
    publication_date = spec["publication_date"]
    release_url = f"{REPOSITORY_URL}/releases/tag/{tag}"
    download_base = f"{REPOSITORY_URL}/releases/download/{tag}"
    reader_by_role = {reader["role"]: reader for reader in spec["readers"]}

    title_ar = (
        "نص المنطق المفتوح — ثلاث طبعات عربية كاملة: العربية المعيارية بالترميزين "
        "الدولي والمشرقي، وصياغة عربية تراثية بالترميز العربي الشرقي واتجاه رياضي يميني"
    )
    title_en = (
        "Open Logic — Three Complete Arabic Editions: MSA International, MSA Machrek, "
        "and Classical Arabic Eastern-Notation RTL"
    )
    description_ar = (
        "يضم هذا الإصدار ثلاث طبعات مستقلة، تغطي كل منها وحدات المحتوى المتتبعة كلها "
        "(722/722): طبعة عربية معيارية بالترميز الدولي، وطبعة عربية معيارية بأرقام المشرق "
        "العربية الهندية، وطبعة مصوغة بأسلوب عربي تراثي مع ترقيم الصفحات والأقسام والترميز "
        "العربي الشرقي والعرض الرياضي من اليمين إلى اليسار. تحفظ المعالجة ذات الاتجاه اليميني "
        "البنية الدلالية للصيغ، وتستعمل نطاقات يسارية موضعية موثقة حيث يلزم ثبات ترتيب بنية "
        "رياضية بعينها. ويصحب الطبعات فهرس مصطلحات ميسر للمراجعين، يبين اللفظ الإنجليزي "
        "والاختيار العربي وسبب الاختيار والبدائل وكل موضع مسجل، مع طلب صريح بإعادة التدقيق. "
        "اجتازت المدخلات بوابات البناء والتغطية والصيغ والروابط والخطوط والفحص البصري وإعادة "
        "الإنتاج الحتمية المثبتة في حزمة الأدلة. الملفات ثابتة التخطيط وغير موسومة بنيويا، ولا "
        "تقدم بوصفها متوافقة مع PDF/UA."
    )
    description_en = (
        "This release contains three standalone complete editions, each covering all 722 "
        "tracked content units: Modern Standard Arabic with international notation, Modern "
        "Standard Arabic with Machrek Arabic-Indic digits, and a Classical-Arabic-style "
        "edition with Eastern-Arabic counters and mathematical notation plus RTL mathematical "
        "presentation. The RTL profile preserves formula semantics and uses documented scoped "
        "LTR fallbacks where a structure's intrinsic order must remain fixed. A reviewer-first "
        "terminology index records the English term, chosen Arabic, rationale, alternatives, "
        "and every recorded location, with explicit double-check prompts. Hash-bound QA "
        "evidence covers builds, corpus/formula/link/font checks, visual inspection, and "
        "deterministic replay. Fixed-layout, untagged, and not represented as PDF/UA."
    )
    zenodo = {
        "title": f"{title_ar} ({title_en})",
        "description": (
            f'<p dir="rtl" lang="ar">{description_ar}</p>'
            f'<p lang="en">{description_en}</p>'
        ),
        "upload_type": "publication",
        "publication_type": "book",
        "creators": [{"name": "Open Logic Project"}],
        "contributors": [
            {"name": "AI typesetting & translation", "type": "Other"}
        ],
        "language": "ara",
        "keywords": [
            "المنطق المفتوح",
            "المنطق الصوري",
            "اللغة العربية",
            "العربية التراثية",
            "Open Logic Project",
            "formal logic",
            "Classical Arabic",
            "Arabic mathematical notation",
            "Arabic-Indic digits",
            "right-to-left mathematics",
            "terminology review",
        ],
        "license": "cc-by-4.0",
        "access_right": "open",
        "doi": CONCEPT_DOI,
        "version": version,
        "publication_date": publication_date,
    }

    cff_lines = [
        "cff-version: 1.2.0",
        "message: "
        + _yaml_quote(
            "يرجى الاستشهاد بهذا الإصدار كما هو موضح أدناه. / "
            "Please cite this edition using the metadata below."
        ),
        "title: " + _yaml_quote(f"{title_ar} ({title_en})"),
        "type: book",
        "authors:",
        "  - name: " + _yaml_quote("Open Logic Project"),
        "version: " + _yaml_quote(version),
        "doi: " + _yaml_quote(CONCEPT_DOI),
        "date-released: " + publication_date,
        "license: CC-BY-4.0",
        "repository-code: " + _yaml_quote(REPOSITORY_URL),
        "url: " + _yaml_quote(release_url),
        "abstract: " + _yaml_quote(f"{description_ar} / {description_en}"),
        "",
    ]

    asset_links = {
        role: f"{download_base}/{reader_by_role[role]['release_filename']}"
        for role in ROLE_ORDER
    }
    index_url = (
        f"{REPOSITORY_URL}/blob/{tag}/evidence/classical/terminology/"
        "EXPERT_REVIEW_START_HERE.md"
    )
    readme = f"""# نص المنطق المفتوح — ثلاث طبعات عربية كاملة (722/722)

يضم الإصدار `{version}` ثلاث طبعات مستقلة كاملة:

- [العربية المعيارية، الترميز الدولي]({asset_links['msa-international']}) — {reader_by_role['msa-international']['pages']} صفحة.
- [العربية المعيارية، ترميز المشرق]({asset_links['msa-machrek']}) — {reader_by_role['msa-machrek']['pages']} صفحة.
- [صياغة عربية تراثية، ترميز عربي شرقي وعرض رياضي يميني]({asset_links['classical-eastern-rtl']}) — {reader_by_role['classical-eastern-rtl']['pages']} صفحة.

تغطي كل طبعة وحدات المحتوى المتتبعة كلها، وعددها 722. تعرض طبعتا العربية المعيارية الصيغ من اليسار إلى اليمين؛ تستعمل الأولى الأرقام `0–9` وتستعمل الثانية أرقام المشرق `٠–٩`. أما الطبعة التراثية فتستعمل ترقيم الصفحات والأقسام والترميز العربي الشرقي والعرض الرياضي من اليمين إلى اليسار، مع نطاقات يسارية موضعية موثقة حيث يقتضي حفظ البنية الرياضية ذلك.

## فهرس المصطلحات للمراجعة

ابدأ من [قائمة المراجعة البشرية المختصرة]({index_url}). وهي تصل كل لفظ وقرار ترجمة بموضعه الدقيق، وتعرض سبب الاختيار والبدائل وسؤال المراجع، ثم تحيل إلى جدول المواضع والسجل الآلي والأجزاء الصغيرة الصالحة للعرض في المتصفح. لا توقف المراجعة البشرية النشر، وتظل جميع الاختيارات قابلة للتصحيح بدليل أفضل.

## البناء والإتاحة

تتضمن حزمة الإصدار المصادر القابلة للتحرير، وأدلة البناء والتغطية والصيغ والروابط والخطوط والفحص البصري وإعادة الإنتاج الحتمية، وبيان SHA-256. الملفات ثابتة التخطيط وغير موسومة بنيويا، ولا تقدم بوصفها متوافقة مع PDF/UA. تحفظ الإصدارات السابقة في تاريخ المستودع والإصدارات؛ والمعرف المفهومي الثابت هو [{CONCEPT_DOI}](https://doi.org/{CONCEPT_DOI}).

## English

This repository publishes three standalone complete Arabic editions of all 722 tracked Open Logic content units: MSA with international notation, MSA with Machrek Arabic-Indic digits, and a Classical-Arabic-style edition with Eastern-Arabic counters/notation and RTL mathematical presentation. The reviewer-first terminology index gives exact locations, choices, rationales, alternatives, and explicit double-check prompts. Prior tags and Zenodo versions remain preserved; the stable concept DOI is [{CONCEPT_DOI}](https://doi.org/{CONCEPT_DOI}).
"""

    release_note_rows = []
    for role in ROLE_ORDER:
        reader = reader_by_role[role]
        release_note_rows.append(
            f"- `{reader['release_filename']}` — {reader['pages']} pages; "
            f"{reader['bytes']} bytes; SHA-256 `{reader['sha256']}`."
        )
    release_notes = f"""# OLP-0722 complete Arabic three-edition release

Version: `{version}`

Release tag: `{tag}`

Stable Zenodo concept DOI: `{CONCEPT_DOI}`

This release preserves the earlier public versions and adds a complete third, Classical-Arabic-style edition. Each reader independently covers all 722 tracked Open Logic content units; no companion PDF is required.

## Principal readers

{os.linesep.join(release_note_rows)}

## Profiles

- **MSA international:** Modern Standard Arabic prose, international mathematical digits `0–9`, and LTR formula order.
- **MSA Machrek:** the same MSA semantic source with Machrek Arabic-Indic mathematical digits `٠–٩` and LTR formula order.
- **Classical Eastern-Arabic RTL:** idiomatic Classical-Arabic-style prose, Eastern-Arabic page/section counters and mathematical presentation, Arabic mathematical letters/symbols where the verified profile maps them, and RTL mathematical presentation. Documented scoped LTR fallbacks preserve structures whose intrinsic order must remain fixed.

The human review entry point is `{PRINCIPAL_REVIEW_FILENAME}`. The complete terminology archive retains the exhaustive Markdown/JSON registers, the UTF-8-with-BOM occurrence CSV, and browser-sized priority and complete shards. Every review row is designed to show the term, Arabic choice, reason, exact location, alternatives, and an explicit request to double-check; expert feedback remains welcome but is not a release gate.

## RyDArab/RamzArab provenance correction

RyDArab and RamzArab are preserved as historical design and provenance evidence rather than used as the production backend. RamzArab's OS/2 `fsType=8` value denotes **editable embedding**, not restricted embedding; an earlier restricted-embedding interpretation was incorrect.

## Verification and preservation

The release specification binds every reader, QA receipt, terminology surface, source file, and evidence file by byte count and SHA-256 before packaging. The packager then verifies the three roles, 722 MSA and 722 Classical source units, terminology usability, archive path safety/CRC/order, public-byte sanitization, and deterministic output. Final build, formula, link, font, visual, page-binding, and replay claims remain in the hash-bound evidence receipts. Fixed-layout, untagged, and not represented as PDF/UA.

Prior GitHub tags/releases and Zenodo versions remain public and unchanged.
"""

    return {
        ".zenodo.json": canonical_json_bytes(zenodo),
        "CITATION.cff": "\n".join(cff_lines).encode("utf-8"),
        "README.md": readme.replace("\r\n", "\n").encode("utf-8"),
        "RELEASE_NOTES_COMPLETE_THREE_EDITIONS.md": release_notes.replace(
            "\r\n", "\n"
        ).encode("utf-8"),
    }


def build_terminology_members(
    repo: Path,
    spec: Mapping[str, Any],
    terminology_files: Sequence[str],
) -> list[ArchiveMember]:
    root_relative = spec["terminology"]["source_root"]
    root = repo / Path(*PurePosixPath(root_relative).parts)
    archive_root = (
        "OpenLogic-ar-OLP-0722-expert-terminology-review-"
        + spec["publication_date"].replace("-", "")
    )
    members = [
        ArchiveMember(f"{archive_root}/{relative}", source=root / relative)
        for relative in terminology_files
    ]
    return sorted(members, key=lambda member: member.archive_name)


def build_source_members(
    repo: Path,
    spec: Mapping[str, Any],
    source_files: Sequence[str],
    generated_metadata: Mapping[str, bytes],
    canonical_spec: bytes,
) -> list[ArchiveMember]:
    archive_root = (
        "OpenLogic-ar-OLP-0722-complete-three-edition-r3-"
        + spec["publication_date"].replace("-", "")
    )
    members = [
        ArchiveMember(f"{archive_root}/{relative}", source=repo / relative)
        for relative in source_files
    ]
    members.extend(
        ArchiveMember(f"{archive_root}/{relative}", data=data)
        for relative, data in generated_metadata.items()
    )
    members.append(
        ArchiveMember(
            f"{archive_root}/release/FINAL_THREE_EDITION_RELEASE_SPEC.json",
            data=canonical_spec,
        )
    )
    names = [member.archive_name for member in members]
    if len(names) != len(set(names)):
        raise ReleaseError("generated metadata collides with a selected source file")
    return sorted(members, key=lambda member: member.archive_name)


def _validate_source_archive_counts(names: Sequence[str]) -> dict[str, int]:
    msa_fragment = "/source/locale/ar/content/"
    classical_fragment = "/source/locale/ar-classical/content/"
    msa = sum(name.endswith(".tex") and msa_fragment in name for name in names)
    classical = sum(
        name.endswith(".tex") and classical_fragment in name for name in names
    )
    if msa != 722 or classical != 722:
        raise ReleaseError(
            "source archive has MSA/Classical content counts "
            f"{msa}/{classical}, expected 722/722"
        )
    return {
        "msa_translated_content_tex_files": msa,
        "classical_content_tex_files": classical,
    }


def write_manifest(paths: Sequence[Path], output: Path) -> None:
    lines = [
        "# SHA-256  bytes  filename",
        "# This manifest covers every upload payload except itself.",
    ]
    for path in paths:
        lines.append(f"{sha256(path)}  {path.stat().st_size}  {path.name}")
    output.write_bytes(("\n".join(lines) + "\n").encode("ascii"))


def package_release(
    repo: Path, spec_path: Path, output_dir: Path
) -> dict[str, Any]:
    repo = repo.resolve()
    if not repo.is_dir():
        raise ReleaseError(f"repository does not exist: {repo}")
    spec = validate_spec_structure(_read_json(spec_path, "release specification"))
    canonical_spec = canonical_json_bytes(spec)

    excluded_source_files: list[str] = []
    try:
        excluded_source_files.append(
            relative_to_repo(repo, spec_path, "release specification")
        )
    except ReleaseError:
        pass
    source_files, terminology_files = verify_release_inputs(
        repo, spec, excluded_source_files
    )

    for relative in source_files:
        scan_public_file(repo / relative, relative)
    terminology_root = (
        repo / Path(*PurePosixPath(spec["terminology"]["source_root"]).parts)
    ).resolve()
    for relative in terminology_files:
        scan_public_file(terminology_root / relative, f"terminology/{relative}")
    scan_public_bytes(canonical_spec, "release specification")

    output_dir = output_dir.resolve()
    if output_dir.exists():
        raise ReleaseError(
            f"refusing to merge with an existing output directory: {output_dir}"
        )
    output_parent = output_dir.parent
    if not output_parent.is_dir():
        raise ReleaseError(
            f"release output parent does not exist: {output_parent}"
        )
    temporary = output_parent / f".{output_dir.name}.tmp-{os.getpid()}"
    if temporary.exists():
        raise ReleaseError(f"temporary release directory already exists: {temporary}")
    temporary.mkdir()

    try:
        public_assets: list[Path] = []
        for reader in spec["readers"]:
            source = resolve_repo_path(
                repo, reader["source"], f"{reader['role']} reader"
            )
            destination = temporary / reader["release_filename"]
            with source.open("rb") as input_stream, destination.open("wb") as output_stream:
                shutil.copyfileobj(input_stream, output_stream, 1024 * 1024)
            if _asset(destination)["sha256"] != reader["sha256"]:
                raise ReleaseError(f"copied reader hash mismatch: {reader['role']}")
            public_assets.append(destination)

        principal_source = terminology_root / spec["terminology"]["principal"]
        principal_output = temporary / PRINCIPAL_REVIEW_FILENAME
        principal_output.write_bytes(principal_source.read_bytes())
        public_assets.append(principal_output)

        terminology_zip = temporary / TERMINOLOGY_ZIP_FILENAME
        terminology_members = build_terminology_members(
            repo, spec, terminology_files
        )
        write_zip(terminology_zip, terminology_members)
        terminology_zip_result = verify_zip(
            terminology_zip, [member.archive_name for member in terminology_members]
        )
        public_assets.append(terminology_zip)

        generated_metadata = render_metadata(spec)
        for relative, data in generated_metadata.items():
            scan_public_bytes(data, f"generated metadata {relative}")

        source_zip = temporary / SOURCE_ZIP_FILENAME
        source_members = build_source_members(
            repo, spec, source_files, generated_metadata, canonical_spec
        )
        write_zip(source_zip, source_members)
        source_zip_result = verify_zip(
            source_zip, [member.archive_name for member in source_members]
        )
        source_zip_result.update(
            _validate_source_archive_counts(
                [member.archive_name for member in source_members]
            )
        )
        public_assets.append(source_zip)

        metadata_dir = temporary / "metadata"
        metadata_dir.mkdir()
        metadata_paths: list[Path] = []
        for relative in GENERATED_ARCHIVE_FILES:
            data = generated_metadata[relative]
            destination = metadata_dir / relative
            destination.write_bytes(data)
            metadata_paths.append(destination)

        receipt_path = temporary / RECEIPT_FILENAME
        receipt: dict[str, Any] = {
            "schema": RECEIPT_SCHEMA,
            "status": "PASS",
            "version": spec["version"],
            "release_tag": spec["release_tag"],
            "publication_date": spec["publication_date"],
            "concept_doi": CONCEPT_DOI,
            "repository_url": REPOSITORY_URL,
            "source_identity": spec["source_identity"],
            "release_spec": {
                "bytes": len(canonical_spec),
                "sha256": sha256_bytes(canonical_spec),
            },
            "readers": [
                {
                    "role": reader["role"],
                    "file": reader["release_filename"],
                    "pages": reader["pages"],
                    "bytes": reader["bytes"],
                    "sha256": reader["sha256"],
                    "qa_receipt": reader["qa_receipt"],
                }
                for reader in spec["readers"]
            ],
            "terminology": {
                **spec["terminology"],
                "principal_release_file": PRINCIPAL_REVIEW_FILENAME,
                "archive_release_file": TERMINOLOGY_ZIP_FILENAME,
                "archive_verification": terminology_zip_result,
            },
            "source_snapshot": spec["source_snapshot"],
            "source_archive": {
                "file": SOURCE_ZIP_FILENAME,
                "verification": source_zip_result,
            },
            "additional_evidence": spec["additional_evidence"],
            "public_text_scan": {
                "status": "PASS",
                "windows_user_profile_paths": 0,
                "credential_like_patterns": 0,
                "private_key_markers": 0,
            },
            "release_payload_without_manifest_or_receipt": [
                _asset(path) for path in public_assets
            ],
            "metadata_sidecars": [
                {
                    "file": f"metadata/{path.name}",
                    "bytes": path.stat().st_size,
                    "sha256": sha256(path),
                }
                for path in metadata_paths
            ],
            "manifest": {
                "file": MANIFEST_FILENAME,
                "scope": "all upload payloads except the manifest itself",
                "includes_this_receipt": True,
            },
            "determinism": {
                "zip_timestamp": "1980-01-01T00:00:00",
                "zip_member_order": "UTF-8 path lexical order",
                "receipt_contains_wall_clock": False,
            },
            "failures": [],
        }
        receipt_bytes = canonical_json_bytes(receipt)
        scan_public_bytes(receipt_bytes, RECEIPT_FILENAME)
        receipt_path.write_bytes(receipt_bytes)

        manifest_path = temporary / MANIFEST_FILENAME
        manifest_inputs = public_assets + [receipt_path]
        write_manifest(manifest_inputs, manifest_path)
        scan_public_file(manifest_path, MANIFEST_FILENAME)

        expected_manifest_lines = [
            f"{sha256(path)}  {path.stat().st_size}  {path.name}"
            for path in manifest_inputs
        ]
        actual_manifest_lines = [
            line
            for line in manifest_path.read_text(encoding="ascii").splitlines()
            if not line.startswith("#")
        ]
        if actual_manifest_lines != expected_manifest_lines:
            raise ReleaseError("manifest readback differs from generated assets")
        for path in public_assets + [manifest_path, receipt_path] + metadata_paths:
            if not path.is_file() or path.stat().st_size <= 0:
                raise ReleaseError(
                    f"release output is missing or empty: {path.name}"
                )

        temporary.rename(output_dir)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise

    return {
        "schema": RECEIPT_SCHEMA,
        "status": "PASS",
        "version": spec["version"],
        "output_files": sorted(
            path.relative_to(output_dir).as_posix()
            for path in output_dir.rglob("*")
            if path.is_file()
        ),
    }


def _inventory_command(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    if not repo.is_dir():
        raise ReleaseError(f"repository does not exist: {repo}")
    spec_path = args.spec.resolve()
    if spec_path.exists():
        raise ReleaseError(
            f"refusing to overwrite release specification: {spec_path}"
        )
    if not spec_path.parent.is_dir():
        raise ReleaseError(
            f"release specification parent does not exist: {spec_path.parent}"
        )
    excluded: list[str] = []
    try:
        excluded.append(
            relative_to_repo(repo, spec_path, "release specification")
        )
    except ReleaseError:
        pass
    spec = build_release_spec(
        repo=repo,
        version=args.version,
        release_tag=args.release_tag,
        publication_date=args.publication_date,
        source_identity=args.source_identity,
        reader_sources={
            "msa-international": args.international_pdf,
            "msa-machrek": args.machrek_pdf,
            "classical-eastern-rtl": args.classical_pdf,
        },
        reader_pages={
            "msa-international": args.international_pages,
            "msa-machrek": args.machrek_pages,
            "classical-eastern-rtl": args.classical_pages,
        },
        reader_qa_sources={
            "msa-international": args.international_qa,
            "msa-machrek": args.machrek_qa,
            "classical-eastern-rtl": args.classical_qa,
        },
        terminology_root=args.terminology_root,
        terminology_qa_source=args.terminology_qa,
        additional_evidence_sources=args.additional_evidence,
        excluded_source_files=excluded,
    )
    payload = canonical_json_bytes(spec)
    scan_public_bytes(payload, "release specification")
    spec_path.write_bytes(payload)
    print(
        json.dumps(
            {
                "schema": SPEC_SCHEMA,
                "status": "PASS",
                "spec": str(spec_path),
                "bytes": len(payload),
                "sha256": sha256_bytes(payload),
            },
            sort_keys=True,
        )
    )
    return 0


def _package_command(args: argparse.Namespace) -> int:
    result = package_release(
        args.repo.resolve(), args.spec.resolve(), args.output_dir
    )
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Hash-bind and deterministically package the three Arabic Open Logic editions."
        )
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    inventory_parser = subparsers.add_parser(
        "inventory",
        help="freeze final reader/index/evidence identities in a specification",
    )
    inventory_parser.add_argument("--repo", type=Path, required=True)
    inventory_parser.add_argument("--version", required=True)
    inventory_parser.add_argument("--release-tag", required=True)
    inventory_parser.add_argument("--publication-date", required=True)
    inventory_parser.add_argument("--source-identity", required=True)
    inventory_parser.add_argument("--international-pdf", required=True)
    inventory_parser.add_argument("--international-pages", type=int, required=True)
    inventory_parser.add_argument("--international-qa", required=True)
    inventory_parser.add_argument("--machrek-pdf", required=True)
    inventory_parser.add_argument("--machrek-pages", type=int, required=True)
    inventory_parser.add_argument("--machrek-qa", required=True)
    inventory_parser.add_argument("--classical-pdf", required=True)
    inventory_parser.add_argument("--classical-pages", type=int, required=True)
    inventory_parser.add_argument("--classical-qa", required=True)
    inventory_parser.add_argument(
        "--terminology-root",
        default="evidence/classical/terminology",
    )
    inventory_parser.add_argument("--terminology-qa", required=True)
    inventory_parser.add_argument(
        "--additional-evidence",
        action="append",
        default=[],
        help=(
            "additional final receipt/manifest to hash-bind and include; repeat as needed"
        ),
    )
    inventory_parser.add_argument("--spec", type=Path, required=True)
    inventory_parser.set_defaults(handler=_inventory_command)

    package_parser = subparsers.add_parser(
        "package",
        help="package exactly the frozen specification and fail on any drift",
    )
    package_parser.add_argument("--repo", type=Path, required=True)
    package_parser.add_argument("--spec", type=Path, required=True)
    package_parser.add_argument("--output-dir", type=Path, required=True)
    package_parser.set_defaults(handler=_package_command)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.handler(args))
    except (OSError, ReleaseError, zipfile.BadZipFile) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
