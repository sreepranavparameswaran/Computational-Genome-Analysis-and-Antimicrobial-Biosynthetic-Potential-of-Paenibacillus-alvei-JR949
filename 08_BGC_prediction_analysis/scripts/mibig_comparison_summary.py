#!/usr/bin/env python3
"""Consolidate MIBiG/ KnownClusterBlast evidence from antiSMASH output files."""
from __future__ import annotations
import argparse, csv, re
from pathlib import Path
from html import unescape

BGC_RE = re.compile(r"\bBGC\d{7}(?:_c\d+)?\b", re.I)
PERCENT_RE = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d+)?)\s*%")
REGION_RE = re.compile(r"region[_\s-]*0*(\d+)", re.I)

def clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return re.sub(r"\s+", " ", text).strip()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--antismash-dir", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    root = args.antismash_dir.resolve()
    if not root.is_dir():
        ap.error(f"antiSMASH directory not found: {root}")
    files = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        low = str(path).lower()
        if any(ext in path.suffix.lower() for ext in (".txt", ".html", ".htm", ".json", ".tsv", ".csv")):
            if "knowncluster" in low or "mibig" in low:
                files.append(path)
    if not files:
        raise SystemExit(
            "No KnownClusterBlast/MIBiG output files were found. "
            "Check that KnownClusterBlast was enabled and that its result files are retained."
        )

    output = []
    for path in sorted(files):
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        text = clean(raw)
        matches = list(BGC_RE.finditer(text))
        for i, match in enumerate(matches):
            left = max(0, match.start() - 300)
            right = min(len(text), match.end() + 500)
            context = text[left:right]
            region_match = REGION_RE.search(str(path))
            percents = PERCENT_RE.findall(context)
            output.append({
                "source_file": str(path.relative_to(root)),
                "region_number_from_filename": region_match.group(1) if region_match else "",
                "mibig_accession": match.group(0),
                "similarity_percent_candidate": percents[0] if percents else "",
                "context_snippet": context[:1000],
            })

    # De-duplicate repeated accession mentions within a source file.
    dedup = {}
    for row in output:
        key = (row["source_file"], row["mibig_accession"])
        if key not in dedup:
            dedup[key] = row
        elif not dedup[key]["similarity_percent_candidate"] and row["similarity_percent_candidate"]:
            dedup[key] = row

    args.out.parent.mkdir(parents=True, exist_ok=True)
    rows = list(dedup.values())
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        fields = ["source_file", "region_number_from_filename", "mibig_accession",
                  "similarity_percent_candidate", "context_snippet"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Collected {len(rows)} MIBiG accession references from {len(files)} source files.")
    print(f"Wrote: {args.out}")
    print("Review context_snippet before treating any extracted percentage as the final cluster similarity.")

if __name__ == "__main__":
    main()
