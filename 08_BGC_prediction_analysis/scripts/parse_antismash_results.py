#!/usr/bin/env python3
"""Create a region-level BGC inventory from antiSMASH GenBank outputs."""
from __future__ import annotations
import argparse
import csv
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

try:
    from Bio import SeqIO
except ImportError as exc:
    raise SystemExit("Biopython is required. Install with: pip install biopython") from exc

STRAIN_NAMES = {
    "jr949": "JR949",
    "dsm29": "DSM 29",
    "a66ix": "A6-6i-x",
    "ts15": "TS-15",
    "blr1": "B-LR1",
}

def first(q, *keys, default=""):
    for key in keys:
        value = q.get(key)
        if value:
            return "; ".join(map(str, value)) if isinstance(value, (list, tuple)) else str(value)
    return default

def get_strain(path: Path, root: Path) -> str:
    rel = path.relative_to(root)
    for part in rel.parts:
        key = re.sub(r"[^a-z0-9]", "", part.lower())
        if key in STRAIN_NAMES:
            return STRAIN_NAMES[key]
    stem = re.sub(r"[^a-z0-9]", "", path.stem.lower())
    for key, name in STRAIN_NAMES.items():
        if stem.startswith(key) or key in stem:
            return name
    return "Unknown"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--antismash-dir", required=True, type=Path,
                    help="Root directory containing strain-specific antiSMASH outputs")
    ap.add_argument("--out-dir", required=True, type=Path)
    args = ap.parse_args()
    root = args.antismash_dir.resolve()
    if not root.is_dir():
        ap.error(f"antiSMASH directory not found: {root}")
    args.out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    seen = set()
    gbk_files = sorted(root.rglob("*.gbk"))
    for gbk in gbk_files:
        strain = get_strain(gbk, root)
        try:
            records = list(SeqIO.parse(str(gbk), "genbank"))
        except Exception as exc:
            print(f"WARNING: could not parse {gbk}: {exc}", file=sys.stderr)
            continue
        for record in records:
            region_features = [f for f in record.features if f.type == "region"]
            if not region_features:
                # Some antiSMASH exports use a whole-record file. The region
                # feature is required to count a BGC, so do not guess from filename.
                continue
            for idx, feature in enumerate(region_features, start=1):
                q = feature.qualifiers
                start = int(feature.location.start) + 1
                end = int(feature.location.end)
                region_no = first(q, "region_number", default=str(idx))
                products = first(q, "product", "products", default="Unspecified")
                key = (strain, record.id, region_no, start, end)
                if key in seen:
                    continue
                seen.add(key)
                cds_count = sum(
                    1 for f in record.features
                    if f.type == "CDS" and f.location.start >= feature.location.start
                    and f.location.end <= feature.location.end
                )
                rows.append({
                    "strain": strain,
                    "record_id": record.id,
                    "region_number": region_no,
                    "start": start,
                    "end": end,
                    "length_bp": end - start + 1,
                    "predicted_product": products,
                    "detection_rule": first(q, "rules", "detection_rule"),
                    "contig_edge": first(q, "contig_edge", default=""),
                    "cds_count": cds_count,
                    "genbank_file": str(gbk.relative_to(root)),
                })

    if not rows:
        raise SystemExit(
            f"No antiSMASH region features were found under {root}. "
            "Check that per-region or annotated GenBank output files are present."
        )

    rows.sort(key=lambda r: (r["strain"], r["record_id"], int(r["start"])))
    inventory = args.out_dir / "bgc_inventory.csv"
    with inventory.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    by_strain = Counter(r["strain"] for r in rows)
    class_counts = Counter()
    for row in rows:
        # Keep the original combined product field in the inventory, but count
        # each named class independently for a class distribution.
        products = re.split(r"\s*[;,]\s*", row["predicted_product"])
        for product in set(p.strip() for p in products if p.strip()):
            class_counts[product] += 1

    with (args.out_dir / "bgc_class_distribution.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["biosynthetic_class", "region_count"])
        for product, count in sorted(class_counts.items(), key=lambda x: (-x[1], x[0].lower())):
            writer.writerow([product, count])

    with (args.out_dir / "bgc_counts_by_strain.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["strain", "region_count"])
        for strain, count in sorted(by_strain.items()):
            writer.writerow([strain, count])

    print(f"Parsed {len(rows)} unique antiSMASH regions from {len(gbk_files)} GenBank files.")
    print(f"Wrote: {inventory}")
    print(f"Wrote: {args.out_dir / 'bgc_class_distribution.csv'}")

if __name__ == "__main__":
    main()
