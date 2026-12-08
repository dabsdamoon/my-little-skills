#!/usr/bin/env python3
"""Mechanical checks for a grounded paper draft.

Reports cited keys missing from the bibliography or not verified in the
citation log, claim tags that do not resolve to usable ledger claims,
unresolved markers, ledger rows with a "not recorded" field, and word
sequences shared with exemplar papers.
Exits 1 when any ERROR is found.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CITE_LATEX = re.compile(r"\\[A-Za-z]*cite[A-Za-z]*\*?(?:\[[^\]]*\]){0,2}\{([^}]*)\}")
CITE_PANDOC = re.compile(r"(?:^|[\s\[;(])-?@([A-Za-z][\w:.\-]*\w)")
BIB_ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,")
CLAIM_TAG = re.compile(r"(?:%|<!--)\s*((?:C\d+\s*,?\s*)+)")
CLAIM_ID = re.compile(r"C\d+")
MARKERS = re.compile(
    r"\[(CITATION NEEDED|CLAIM NEEDS EVIDENCE|PLACEHOLDER - VERIFY|NOVELTY UNCHECKED|ASSUMED|AUTHOR INPUT NEEDED)[^\]]*\]"
)
USABLE_CITATION = {"verified", "exists-unchecked"}
USABLE_CLAIM = {"supported", "scoped"}


def read_table(path: Path, id_column: str) -> dict[str, str]:
    """Map the id column to the status column of every Markdown table in path."""
    rows: dict[str, str] = {}
    header: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        lowered = [c.lower() for c in cells]
        if header is None:
            header = lowered if id_column in lowered and "status" in lowered else None
            continue
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        if len(cells) == len(header):
            row = dict(zip(header, cells))
            status = row["status"].strip("` ").lower().split()
            rows[row[id_column].strip("` ")] = status[0] if status else ""
    return rows


def strip_comments(line: str) -> str:
    line = re.sub(r"(?<!\\)%.*", "", line)
    return re.sub(r"<!--.*?-->", "", line)


def cited_keys(text: str) -> list[str]:
    keys: list[str] = []
    for match in CITE_LATEX.finditer(text):
        keys += [k.strip() for k in match.group(1).split(",") if k.strip()]
    keys += CITE_PANDOC.findall(text)
    return keys


def tokens(text: str) -> list[str]:
    text = CITE_LATEX.sub(" ", text)
    text = re.sub(r"\\[A-Za-z]+\*?", " ", text)
    return re.findall(r"[a-z0-9]+", text.lower())


def overlaps(manuscript: list[tuple[str, str]], exemplar_text: str, n: int) -> list[tuple[str, str]]:
    exemplar = tokens(exemplar_text)
    grams = {tuple(exemplar[i:i + n]) for i in range(len(exemplar) - n + 1)}
    flat: list[tuple[str, str]] = []
    for where, line in manuscript:
        flat += [(where, t) for t in tokens(strip_comments(line))]
    spans: list[tuple[str, str]] = []
    i = 0
    while i <= len(flat) - n:
        if tuple(t for _, t in flat[i:i + n]) in grams:
            end = i + n
            while end < len(flat) and tuple(t for _, t in flat[end - n + 1:end + 1]) in grams:
                end += 1
            spans.append((flat[i][0], " ".join(t for _, t in flat[i:end])))
            i = end
        else:
            i += 1
    return spans


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript", nargs="+", required=True, type=Path)
    parser.add_argument("--bib", nargs="*", default=[], type=Path)
    parser.add_argument("--citations", type=Path, help="citations.md log with key and status columns")
    parser.add_argument("--ledger", type=Path, help="evidence-ledger.md with id and status columns")
    parser.add_argument("--exemplar", nargs="*", default=[], type=Path)
    parser.add_argument("--ngram", type=int, default=6)
    args = parser.parse_args(argv)

    errors: list[str] = []
    warnings: list[str] = []
    bib_keys = {
        key
        for bib in args.bib
        for kind, key in BIB_ENTRY.findall(bib.read_text(encoding="utf-8"))
        if kind.lower() not in {"comment", "string", "preamble"}
    }
    statuses = read_table(args.citations, "key") if args.citations else {}
    claims = read_table(args.ledger, "id") if args.ledger else {}

    lines: list[tuple[str, str]] = []
    cited: dict[str, str] = {}
    for path in args.manuscript:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            where = f"{path.name}:{lineno}"
            lines.append((where, line))
            for key in cited_keys(strip_comments(line)):
                cited.setdefault(key, where)
            for tag in CLAIM_TAG.findall(line):
                for claim in CLAIM_ID.findall(tag):
                    if args.ledger is None:
                        continue
                    if claim not in claims:
                        errors.append(f"{where}: claim tag {claim} is not in the ledger")
                    elif claims[claim] not in USABLE_CLAIM:
                        errors.append(f"{where}: claim {claim} has status '{claims[claim]}', not supported or scoped")
            for marker in MARKERS.finditer(line):
                warnings.append(f"{where}: unresolved marker {marker.group(0)}")

    for key, where in sorted(cited.items()):
        if args.bib and key not in bib_keys:
            errors.append(f"{where}: cited key '{key}' is not in the bibliography")
        if args.citations is not None:
            status = statuses.get(key)
            if status is None:
                errors.append(f"{where}: cited key '{key}' has no row in the citation log")
            elif status not in USABLE_CITATION:
                errors.append(f"{where}: cited key '{key}' has status '{status}'")
    if args.ledger is not None:
        for lineno, line in enumerate(args.ledger.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("|") and "not recorded" in line.lower():
                row = line.strip().strip("|").split("|")[0].strip("` ")
                warnings.append(
                    f"{args.ledger.name}:{lineno}: row {row} has a 'not recorded' field; "
                    "state the gap in the paper in plain words and list it for the author"
                )
    for exemplar in args.exemplar:
        for where, span in overlaps(lines, exemplar.read_text(encoding="utf-8"), args.ngram):
            warnings.append(f"{where}: shares '{span}' with {exemplar.name}")

    for message in errors:
        print(f"ERROR {message}")
    for message in warnings:
        print(f"WARN  {message}")
    print(f"checked {len(cited)} cited keys; {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
