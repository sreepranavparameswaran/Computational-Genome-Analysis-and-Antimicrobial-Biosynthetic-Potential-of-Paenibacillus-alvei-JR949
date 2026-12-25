#!/usr/bin/env python3
"""
eggNOG-mapper CLI workflow and COG functional classification for Paenibacillus alvei JR949.

Runs eggNOG-mapper on the JR949 protein FASTA file, then summarizes the
COG functional categories in the resulting annotation file.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt


ORGANISM = "Paenibacillus alvei JR949"
DEFAULT_INPUT = "JR949-Proteins.fasta"
CATEGORY_DESCRIPTIONS = {
    "A": "RNA processing and modification",
    "B": "Chromatin structure and dynamics",
    "C": "Energy production and conversion",
    "D": "Cell cycle control, cell division, chromosome partitioning",
    "E": "Amino acid transport and metabolism",
    "F": "Nucleotide transport and metabolism",
    "G": "Carbohydrate transport and metabolism",
    "H": "Coenzyme transport and metabolism",
    "I": "Lipid transport and metabolism",
    "J": "Translation, ribosomal structure and biogenesis",
    "K": "Transcription",
    "L": "Replication, recombination and repair",
    "M": "Cell wall/membrane/envelope biogenesis",
    "N": "Cell motility",
    "O": "Posttranslational modification, protein turnover, chaperones",
    "P": "Inorganic ion transport and metabolism",
    "Q": "Secondary metabolites biosynthesis, transport and catabolism",
    "R": "General function prediction only",
    "S": "Function unknown",
    "T": "Signal transduction mechanisms",
    "U": "Intracellular trafficking, secretion, and vesicular transport",
    "V": "Defense mechanisms",
    "W": "Extracellular structures",
    "X": "Mobilome: prophages, transposons",
    "Y": "Nuclear structure",
    "Z": "Cytoskeleton",
}

PROCESS_GROUPS = {
    "Cellular processes and signaling": set("DMNOTUVWZ"),
    "Information storage and processing": set("ABJKL"),
    "Metabolism": set("CEFGHIPQ"),
    "Poorly characterized": set("RS"),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run eggNOG-mapper CLI and summarize COG functional categories."
    )
    parser.add_argument("-i", "--input", default=DEFAULT_INPUT,
                        help=f"Protein FASTA input (default: {DEFAULT_INPUT})")
    parser.add_argument("--data-dir", required=True,
                        help="Path to the local eggNOG-mapper database directory.")
    parser.add_argument("-o", "--output-dir", default="eggnog_cog_results",
                        help="Output directory (default: eggnog_cog_results).")
    parser.add_argument("--prefix", default="JR949_eggnog",
                        help="eggNOG-mapper output prefix.")
    parser.add_argument("--cpu", type=int, default=8,
                        help="Number of CPU threads (default: 8).")
    parser.add_argument("--itype", choices=("proteins", "CDS"), default="proteins",
                        help="Input sequence type (default: proteins).")
    parser.add_argument("--emapper", default="emapper.py",
                        help="eggNOG-mapper executable (default: emapper.py).")
    parser.add_argument("--skip-annotation", action="store_true",
                        help="Skip eggNOG-mapper execution and summarize an existing annotations file.")
    parser.add_argument("--annotations",
                        help="Existing .emapper.annotations file; used with --skip-annotation.")
    return parser.parse_args()


def count_fasta_records(fasta_path: Path) -> int:
    count = 0
    with fasta_path.open(encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if line.startswith(">"):
                count += 1
    if count == 0:
        raise ValueError(f"No FASTA records found in {fasta_path}")
    return count


def run_emapper(args: argparse.Namespace, output_dir: Path) -> Path:
    executable = shutil.which(args.emapper)
    if executable is None:
        raise FileNotFoundError(
            f"Could not find '{args.emapper}'. Install eggNOG-mapper and ensure emapper.py is in PATH."
        )

    input_path = Path(args.input).resolve()
    data_dir = Path(args.data_dir).resolve()
    if not input_path.is_file():
        raise FileNotFoundError(f"Input FASTA not found: {input_path}")
    if not data_dir.is_dir():
        raise NotADirectoryError(f"eggNOG database directory not found: {data_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    command = [
        executable,
        "-i", str(input_path),
        "--itype", args.itype,
        "--data_dir", str(data_dir),
        "-o", args.prefix,
        "--output_dir", str(output_dir.resolve()),
        "--cpu", str(args.cpu),
    ]

    print("Running eggNOG-mapper:")
    print(" ".join(command))
    subprocess.run(command, check=True)

    annotations_path = output_dir / f"{args.prefix}.emapper.annotations"
    if not annotations_path.is_file():
        raise FileNotFoundError(
            f"Expected annotation output was not created: {annotations_path}"
        )
    return annotations_path


def read_emapper_annotations(path: Path):
    header = None
    records = []

    with path.open(encoding="utf-8", errors="replace") as handle:
        for raw_line in handle:
            line = raw_line.rstrip("\n")
            if not line:
                continue
            if line.startswith("##"):
                continue
            if line.startswith("#query"):
                header = line.lstrip("#").split("\t")
                continue
            if line.startswith("#"):
                continue
            if header is None:
                raise ValueError(
                    "Could not locate the '#query' header in the annotation file."
                )
            values = line.split("\t")
            if len(values) < len(header):
                values.extend([""] * (len(header) - len(values)))
            records.append(dict(zip(header, values)))

    if not records:
        raise ValueError(f"No annotation records found in {path}")
    if "query" not in header or "COG_category" not in header:
        raise ValueError(
            "The annotation file must contain 'query' and 'COG_category' columns."
        )
    return records


def summarize_categories(records):
    category_to_queries = defaultdict(set)
    classified_queries = set()
    all_queries = set()

    for record in records:
        query = record.get("query", "").strip()
        if not query:
            continue
        all_queries.add(query)
        raw_categories = record.get("COG_category", "").strip()
        if not raw_categories or raw_categories in {"-", "NA", "nan"}:
            continue

        categories = {
            character for character in raw_categories
            if character in CATEGORY_DESCRIPTIONS
        }
        if categories:
            classified_queries.add(query)
            for category in categories:
                category_to_queries[category].add(query)

    rows = []
    for category in sorted(category_to_queries):
        count = len(category_to_queries[category])
        rows.append({
            "COG_category": category,
            "Description": CATEGORY_DESCRIPTIONS[category],
            "CDS_or_proteins": count,
            "Percentage_of_input": round(count / len(all_queries) * 100, 2),
            "Process": next(
                (group for group, members in PROCESS_GROUPS.items()
                 if category in members),
                "Other",
            ),
        })

    return rows, len(all_queries), len(classified_queries)


def write_outputs(rows, total_queries, classified_queries, output_dir: Path,
                  annotations_path: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "COG_category_summary.csv"
    report_path = output_dir / "COG_analysis_summary.md"
    plot_path = output_dir / "COG_category_distribution.png"

    fieldnames = [
        "COG_category", "Description", "Process",
        "CDS_or_proteins", "Percentage_of_input",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    report = [
        "# COG Functional Classification",
        "",
        f"**Organism:** *{ORGANISM}*  ",
        "**Analysis tool:** eggNOG-mapper CLI  ",
        "**Input:** Protein FASTA  ",
        f"**Annotation output:** `{annotations_path.name}`",
        "",
        "## Classification summary",
        "",
        f"- Input sequences annotated: **{total_queries:,}**",
        f"- Sequences assigned at least one COG category: **{classified_queries:,}**",
        f"- Sequences classified: **{classified_queries / total_queries * 100:.2f}%**",
        "",
        "## COG category distribution",
        "",
        "| Category | Functional description | Process | Sequences | % of input |",
        "|:---:|---|---|---:|---:|",
    ]

    for row in rows:
        report.append(
            f"| {row['COG_category']} | {row['Description']} | "
            f"{row['Process']} | {row['CDS_or_proteins']} | "
            f"{row['Percentage_of_input']:.2f}% |"
        )

    report += [
        "",
        "## Interpretation",
        "",
        "The distribution summarizes the COG functional categories assigned "
        "to the JR949 protein sequences by eggNOG-mapper. A sequence can carry "
        "more than one COG category; therefore, category counts are not "
        "mutually exclusive and should not be summed to obtain the number of "
        "unique classified sequences.",
        "",
        "## Output files",
        "",
        f"- `{annotations_path.name}`: eggNOG-mapper functional annotation output.",
        "- `COG_category_summary.csv`: COG category counts and percentages.",
        "- `COG_analysis_summary.md`: classification summary.",
        "- `COG_category_distribution.png`: COG category distribution plot.",
        "",
    ]
    report_path.write_text("\n".join(report), encoding="utf-8")

    labels = [row["COG_category"] for row in rows]
    counts = [row["CDS_or_proteins"] for row in rows]

    fig, ax = plt.subplots(figsize=(13, 6.5))
    bars = ax.bar(labels, counts)
    ax.set_title(f"Distribution of COG Functional Categories: {ORGANISM}")
    ax.set_xlabel("COG functional category")
    ax.set_ylabel("Number of sequences")
    ax.grid(axis="y", linestyle=":", alpha=0.4)
    ax.set_axisbelow(True)

    for bar, value in zip(bars, counts):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value),
            ha="center",
            va="bottom",
            fontsize=8,
        )

    fig.tight_layout()
    fig.savefig(plot_path, dpi=300, bbox_inches="tight")
    plt.close(fig)

    return csv_path, report_path, plot_path


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output_dir)

    try:
        if args.skip_annotation:
            if not args.annotations:
                raise ValueError("--annotations is required with --skip-annotation.")
            annotations_path = Path(args.annotations)
            if not annotations_path.is_file():
                raise FileNotFoundError(f"Annotation file not found: {annotations_path}")
        else:
            annotations_path = run_emapper(args, output_dir)

        records = read_emapper_annotations(annotations_path)
        rows, total_queries, classified_queries = summarize_categories(records)

        if total_queries == 0:
            raise ValueError("No query sequences were found in the annotation output.")

        csv_path, report_path, plot_path = write_outputs(
            rows, total_queries, classified_queries, output_dir, annotations_path
        )

        print("\nCOG analysis completed successfully.")
        print(f"Sequences: {total_queries:,}")
        print(
            f"Classified: {classified_queries:,} "
            f"({classified_queries / total_queries * 100:.2f}%)"
        )
        print(f"Category summary: {csv_path}")
        print(f"Markdown report: {report_path}")
        print(f"Distribution plot: {plot_path}")
        return 0

    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
