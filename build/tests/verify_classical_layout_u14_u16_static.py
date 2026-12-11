from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FILES = {
    "U14": REPO
    / "edition/raw-content/normal-modal-logic/syntax-and-semantics/substitution.tex",
    "U15": REPO
    / "edition/raw-content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex",
    "U16": REPO
    / "edition/raw-content/normal-modal-logic/syntax-and-semantics/schemas.tex",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def compact(value: str) -> str:
    return re.sub(r"\s+", "", value)


def semantic_math(value: str) -> str:
    value = re.sub(r"\\begin\{aligned\}(?:\[t\])?", "", value)
    value = value.replace(r"\end{aligned}", "")
    for token in (r"\[", r"\]", r"\(", r"\)", "$", "&", r"\\", "{}"):
        value = value.replace(token, "")
    return compact(value).rstrip(".")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


def tex_braces_balanced(value: str) -> bool:
    depth = 0
    for raw_line in value.splitlines():
        line = re.split(r"(?<!\\)%", raw_line, maxsplit=1)[0]
        index = 0
        while index < len(line):
            char = line[index]
            if char == "\\":
                index += 2
                continue
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth < 0:
                    return False
            index += 1
    return depth == 0


def split_table(value: str, delimiter: str) -> list[str]:
    parts: list[str] = []
    start = 0
    index = 0
    aligned_depth = 0
    begin = r"\begin{aligned}"
    end = r"\end{aligned}"
    while index < len(value):
        if value.startswith(begin, index):
            aligned_depth += 1
            index += len(begin)
            continue
        if value.startswith(end, index):
            aligned_depth -= 1
            index += len(end)
            continue
        if aligned_depth == 0 and value.startswith(delimiter, index):
            parts.append(value[start:index])
            index += len(delimiter)
            start = index
            continue
        index += 1
    parts.append(value[start:])
    require(aligned_depth == 0, "unbalanced aligned environment in U16 table")
    return parts


raw = {name: path.read_bytes() for name, path in FILES.items()}
text = {name: value.decode("utf-8") for name, value in raw.items()}

for name in FILES:
    require(not raw[name].startswith(b"\xef\xbb\xbf"), f"{name}: unexpected UTF-8 BOM")
    require(b"\r\n" not in raw[name], f"{name}: CRLF introduced")
    require(tex_braces_balanced(text[name]), f"{name}: unbalanced TeX braces")

banned_size_commands = (
    r"\small",
    r"\footnotesize",
    r"\scriptsize",
    r"\tiny",
    r"\resizebox",
    r"\scalebox",
    r"\adjustbox",
    r"\maxwidth",
)

# U14: the abbreviation is explicit, and all eleven inductive cases survive.
u14 = text["U14"]
u14_region = u14[u14.index(r"\begin{enumerate}") : u14.index(r"\end{enumerate}")]
u14_compact = compact(u14_region)
sigma_definition = compact(
    r"\sigma = \bigl(\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}\bigr)."
)
require(sigma_definition in u14_compact, "U14: explicit simultaneous-substitution abbreviation missing")

case_markers = [
    r"\indcase{!A}{\lfalse}",
    r"\indcase{!A}{\ltrue}",
    r"\indcase{!A}{q}",
    r"\indcase{!A}{p_i}",
    r"\indcase{!A}{\lnot!B}",
    r"\indcase{!A}{(!B\land!C)}",
    r"\indcase{!A}{(!B\lor!C)}",
    r"\indcase{!A}{(!B\lif!C)}",
    r"\indcase{!A}{(!B\liff!C)}",
    r"\indcase{!A}{\Box!B}",
    r"\indcase{!A}{\Diamond!B}",
]
for marker in case_markers:
    require(compact(marker) in u14_compact, f"U14: missing inductive case {marker}")

expected_tags = ["prvFalse", "prvTrue", "prvNot", "prvAnd", "prvOr", "prvIf", "prvIff", "prvDiamond"]
actual_tags = re.findall(r"\\tagitem\{([^}]+)\}", u14_region)
require(actual_tags == expected_tags, f"U14: tag branches changed: {actual_tags}")
require(
    u14_region.count(r"\SSubst{\indfrm}{\sigma}") == 9,
    "U14: expected one abbreviated left-hand substitution in each remaining case",
)
require(
    u14_region.count(r"\begin{aligned}") == 9
    and u14_region.count(r"\end{aligned}") == 9,
    "U14: expected nine balanced full-size aligned case displays",
)

u14_aligned = re.findall(
    r"\\begin\{aligned\}(.*?)\\end\{aligned\}", u14_region, flags=re.DOTALL
)
u14_equations = [semantic_math(value) for value in u14_aligned]
expected_u14_equations = [
    semantic_math(r"\SSubst{\indfrm}{\sigma} = q"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = !D_i"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \lnot \SSubst{!B}{\sigma}"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \bigl(\SSubst{!B}{\sigma} \land \SSubst{!C}{\sigma}\bigr)"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \bigl(\SSubst{!B}{\sigma} \lor \SSubst{!C}{\sigma}\bigr)"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \bigl(\SSubst{!B}{\sigma} \lif \SSubst{!C}{\sigma}\bigr)"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \bigl(\SSubst{!B}{\sigma} \liff \SSubst{!C}{\sigma}\bigr)"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \Box \SSubst{!B}{\sigma}"),
    semantic_math(r"\SSubst{\indfrm}{\sigma} = \Diamond \SSubst{!B}{\sigma}"),
]
require(u14_equations == expected_u14_equations, "U14: equation inventory changed")
require(
    compact(r"\tagitem{prvFalse}{\indcase{!A}{\lfalse}") in u14_compact
    and compact(r"\tagitem{prvTrue}{\indcase{!A}{\ltrue}") in u14_compact,
    "U14: truth-constant branches changed",
)
require(
    compact(r"q \not\ident p_i") in u14_compact
    and compact(r"i = 1") in u14_compact
    and compact(r"\dots") in u14_compact
    and compact(r"n") in u14_compact,
    "U14: freshness condition changed",
)

# U15: only the long satisfaction assertion moves to display math.
u15 = text["U15"]
u15_anchor = u15.index(r"\begin{prop}\ollabel{prop:valid-taut}")
u15_region = u15[u15_anchor : u15.index(r"\end{proof}", u15_anchor) + len(r"\end{proof}")]
u15_display = re.findall(r"\\\[(.*?)\\\]", u15_region, flags=re.DOTALL)
require(len(u15_display) == 1, "U15: expected exactly one proof-local display")
u15_satisfaction = semantic_math(u15_display[0])
expected_u15_satisfaction = semantic_math(
    r"\mSat/{M}{\SSubst{!A}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}}[w]"
)
require(u15_satisfaction == expected_u15_satisfaction, "U15: satisfaction formula changed")
for fragment in (
    "نسلك طريق المعاكس النقيض.",
    r"\pAssign{v}(p_i) = \True",
    r"\mSat{M}{!D_i}[w]",
    r"q \notin \{p_1, \dots, p_n \}",
    r"\pSat/{v}{!A}",
    r"!A",
):
    require(compact(fragment) in compact(u15_region), f"U15: proof invariant missing: {fragment}")

# U16: two wrapped full-size columns, six paired rows, unchanged caption/label.
u16 = text["U16"]
table_start = u16.index(r"\begin{table}[t]")
table_end = u16.index(r"\end{table}", table_start) + len(r"\end{table}")
u16_region = u16[table_start:table_end]
require(
    r"\begin{tabular}{@{}|p{0.46\linewidth}||p{0.46\linewidth}|@{}}" in u16_region,
    "U16: padding-free wrapped-column specification missing",
)
require(u16_region.count(r"\begin{aligned}[t]") == 6, "U16: expected six explicitly wrapped cells")
require(u16_region.count(r"\end{aligned}") == 6, "U16: unbalanced wrapped cells")
require(r"{\emph{مخططات صالحة}}" in u16_region, "U16: valid header changed")
require(r"{\emph{مخططات غير صالحة}}" in u16_region, "U16: invalid header changed")
require(r"\caption{المخططات الصالحة وغير الصالحة.}" in u16_region, "U16: caption changed")
require(r"\ollabel{tab:valid-invalidSchemas}" in u16_region, "U16: label changed")

tabular_match = re.search(
    r"\\begin\{tabular\}\{.*?\}(.*?)\\end\{tabular\}", u16_region, flags=re.DOTALL
)
require(tabular_match is not None, "U16: table body not found")
table_body = tabular_match.group(1).replace(r"\hline", "")
table_rows = [row.strip() for row in split_table(table_body, r"\\") if row.strip()]
require(len(table_rows) == 7, f"U16: expected header plus six rows, found {len(table_rows)}")
table_cells = [split_table(row, "&") for row in table_rows]
require(all(len(row) == 2 for row in table_cells), "U16: a row no longer has two columns")

actual_u16_pairs = [
    tuple(semantic_math(cell) for cell in row) for row in table_cells[1:]
]
expected_u16_pairs = [
    (
        semantic_math(r"\Box(!A \lif !B) \lif (\Diamond !A \lif \Diamond !B)"),
        semantic_math(r"\Box (!A \lor !B) \lif (\Box !A \lor \Box !B)"),
    ),
    (
        semantic_math(r"\Diamond (!A \lif !B) \lif (\Box !A \lif \Diamond !B)"),
        semantic_math(r"(\Diamond !A \land \Diamond !B) \lif \Diamond (!A \land !B)"),
    ),
    (
        semantic_math(r"\Box (!A \land !B) \liff (\Box !A \land \Box !B)"),
        semantic_math(r"!A \lif \Box !A"),
    ),
    (
        semantic_math(r"\Box !A \lif \Box (!B \lif !A)"),
        semantic_math(r"\Box \Diamond !A \lif !B"),
    ),
    (
        semantic_math(r"\lnot \Diamond !A \lif \Box (!A \lif !B)"),
        semantic_math(r"\Box \Box !A \lif \Box !A"),
    ),
    (
        semantic_math(r"\Diamond (!A \lor !B) \liff (\Diamond !A \lor \Diamond !B)"),
        semantic_math(r"\Box \Diamond !A \lif \Diamond \Box !A"),
    ),
]
require(actual_u16_pairs == expected_u16_pairs, "U16: formula row/column inventory changed")

target_regions = {"U14": u14_region, "U15": u15_region, "U16": u16_region}
banned_found = {
    name: [command for command in banned_size_commands if command in region]
    for name, region in target_regions.items()
}
require(not any(banned_found.values()), f"font scaling command introduced: {banned_found}")

semantic_payloads = {
    "U14": {
        "cases": case_markers,
        "tags": actual_tags,
        "abbreviation": semantic_math(sigma_definition),
        "equations": u14_equations,
    },
    "U15": {
        "satisfaction": u15_satisfaction,
        "proof_invariants": [
            r"\pAssign{v}(p_i)=\True",
            r"\mSat{M}{!D_i}[w]",
            r"q\notin\{p_1,\dots,p_n\}",
            r"\pSat/{v}{!A}",
        ],
    },
    "U16": {"row_pairs": actual_u16_pairs},
}

result = {
    "status": "PASS",
    "test_kind": "non-TeX static structural and semantic inventory",
    "tex_invoked": False,
    "files": {
        name: {
            "path": str(FILES[name].relative_to(REPO)).replace("\\", "/"),
            "bytes": len(raw[name]),
            "sha256": sha256_bytes(raw[name]),
            "line_count": text[name].count("\n"),
            "line_endings": "LF",
            "utf8_bom": False,
        }
        for name in FILES
    },
    "checks": {
        "U14_case_count": len(case_markers),
        "U14_tag_branches": actual_tags,
        "U14_aligned_case_displays": len(u14_equations),
        "U15_displayed_satisfaction_formulas": len(u15_display),
        "U16_table_rows_excluding_header": len(actual_u16_pairs),
        "U16_columns": 2,
        "U16_wrapped_cells": u16_region.count(r"\begin{aligned}[t]"),
        "caption_and_label_preserved": True,
        "banned_size_commands": banned_found,
        "all_braces_balanced": True,
    },
    "semantic_fingerprints": {
        name: sha256_text(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        for name, payload in semantic_payloads.items()
    },
}

print(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2))
