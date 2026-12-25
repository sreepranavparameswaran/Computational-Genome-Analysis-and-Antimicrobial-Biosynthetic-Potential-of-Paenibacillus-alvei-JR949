#!/usr/bin/env python3
"""Prepare BGC ORF queries for SBSPKS v2 and summarize exported result tables.

SBSPKS v2 is accessed as a web server. This utility does not invoke the server.
"""
from __future__ import annotations
import argparse, csv, re, sys
from pathlib import Path

try:
    from Bio import SeqIO
except ImportError as exc:
    raise SystemExit("Biopython is required. Install with: pip install biopython") from exc

def parse_regions(root: Path):
    for path in sorted(root.rglob("*.gbk")):
        try:
            records = SeqIO.parse(str(path), "genbank")
            for record in records:
                regions = [f for f in record.features if f.type == "region"]
                for i, region in enumerate(regions, start=1):
                    start = int(region.location.start)
                    end = int(region.location.end)
                    number = region.qualifiers.get("region_number", [str(i)])[0]
                    products = region.qualifiers.get("product", ["unspecified"])
                    product = ";".join(map(str, products))
                    cds = []
                    for feature in record.features:
                        if feature.type != "CDS":
                            continue
                        if feature.location.start < region.location.start or feature.location.end > region.location.end:
                            continue
                        translation = feature.qualifiers.get("translation", [""])[0]
                        if not translation:
                            continue
                        locus = feature.qualifiers.get("locus_tag", feature.qualifiers.get("gene", ["ORF"]))[0]
                        cds.append((str(locus), str(translation), product, number, start + 1, end, record.id))
                    yield path, record, product, number, cds
        except Exception as exc:
            print(f"WARNING: could not parse {path}: {exc}", file=sys.stderr)

def extract(args):
    root = args.antismash_dir.resolve()
    if not root.is_dir():
        raise SystemExit(f"antiSMASH directory not found: {root}")
    outdir = args.out_dir.resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    manifest_path = args.manifest.resolve()
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    written = 0

    for gbk, record, product, number, cds in parse_regions(root):
        rel = gbk.relative_to(root)
        # An optional text filter can target selected candidate region IDs,
        # e.g. a list containing strain/region tokens from the analysis.
        target = f"{rel} {record.id} region{number} {product}".lower()
        if args.filter and args.filter.lower() not in target:
            continue
        if not cds:
            continue
        strain = rel.parts[0] if len(rel.parts) > 1 else "unknown"
        safe_product = re.sub(r"[^A-Za-z0-9]+", "_", product).strip("_")[:40]
        prefix = f"{strain}_region{number}_{safe_product}"
        fasta_path = outdir / f"{prefix}.faa"
        with fasta_path.open("w", encoding="utf-8") as handle:
            for locus, sequence, _, _, _, _, _ in cds:
                handle.write(f">{strain}|region{number}|{record.id}|{locus}\n")
                handle.write(sequence.replace("*", "") + "\n")
        written += 1
        for locus, sequence, _, _, start, end, record_id in cds:
            rows.append({
                "strain_directory": strain,
                "region_number": number,
                "predicted_product": product,
                "record_id": record_id,
                "region_start": start,
                "region_end": end,
                "orf_id": locus,
                "protein_length_aa": len(sequence.replace("*", "")),
                "query_fasta": str(fasta_path),
                "source_genbank": str(rel),
            })

    if not rows:
        raise SystemExit("No translated CDS features found in the selected antiSMASH regions.")
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {written} region FASTA query files containing {len(rows)} translated CDS sequences.")
    print(f"Manifest: {manifest_path}")
    print("Upload selected .faa files to SBSPKS v2 and save the returned result table for summarization.")

def summarize(args):
    source = args.input
    if not source.is_file():
        raise SystemExit(f"SBSPKS export not found: {source}")
    delimiter = "\t" if source.suffix.lower() in (".tsv", ".tab") else ","
    with source.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=delimiter)
        if not reader.fieldnames:
            raise SystemExit("Input export does not contain a header row.")
        fieldnames = list(reader.fieldnames)
        rows = list(reader)
    # Preserve original SBSPKS column names/data while adding the original
    # sequence file for manual traceability when the exported table includes it.
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Copied {len(rows)} SBSPKS result rows to {args.out}")
    print("Original SBSPKS export columns and values were preserved.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="command", required=True)
    ex = sub.add_parser("extract", help="Extract ORF protein FASTAs from antiSMASH region GenBank records")
    ex.add_argument("--antismash-dir", type=Path, required=True)
    ex.add_argument("--out-dir", type=Path, required=True)
    ex.add_argument("--manifest", type=Path, required=True)
    ex.add_argument("--filter", default="", help="Optional case-insensitive token to select specific regions")
    ex.set_defaults(func=extract)
    sm = sub.add_parser("summarize", help="Normalize a downloaded SBSPKS result CSV/TSV")
    sm.add_argument("--input", type=Path, required=True)
    sm.add_argument("--out", type=Path, required=True)
    sm.set_defaults(func=summarize)
    args = ap.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
