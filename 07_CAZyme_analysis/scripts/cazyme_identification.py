#!/usr/bin/env python3

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Set, Tuple

FAMILY_PATTERN = re.compile(r"(?<![A-Za-z0-9])(?:GH|GT|CBM|CE|AA|PL)\d+[A-Za-z]?(?![A-Za-z0-9])|(?<![A-Za-z0-9])SLH(?![A-Za-z0-9])", re.I)
CATEGORY_NAMES = {
    "GH": "Glycoside hydrolases",
    "GT": "Glycotransferases",
    "CBM": "Carbohydrate-binding molecules",
    "CE": "Carbohydrate esterases",
    "AA": "Auxiliary activities",
    "PL": "Polysaccharide lyases",
    "SLH": "Surface-layer homology domain",
}
CATEGORY_ORDER = ["GH", "GT", "CBM", "CE", "AA", "PL", "SLH"]


def category_for_family(family: str) -> str:
    if family.upper() == "SLH":
        return "SLH"
    match = re.match(r"[A-Za-z]+", family)
    if not match:
        return "Other"
    prefix = match.group(0).upper()
    return prefix if prefix in CATEGORY_NAMES else "Other"


def locate_dbcan_output(output_dir: Path) -> Path:
    candidates = [
        output_dir / "cgc_standard.out",
        output_dir / "cgc_standard.tsv",
        output_dir / "cgc.out",
        output_dir / "cgc_standard_out.tsv",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    names = ", ".join(p.name for p in candidates)
    raise FileNotFoundError(
        f"No CGC output file found in {output_dir}. Expected one of: {names}. "
        "Check that the dbCAN run included CGC prediction (for example, --cluster)."
    )


def run_dbcan(genome: Path, db_dir: Path, output_dir: Path, threads: int,
              executable: str) -> Path:
    """Run the legacy run_dbcan command-line interface on a prokaryotic genome."""
    if not genome.is_file():
        raise FileNotFoundError(f"Genome FASTA not found: {genome}")
    if not db_dir.is_dir():
        raise NotADirectoryError(f"dbCAN database directory not found: {db_dir}")

    program = shutil.which(executable)
    if program is None:
        raise RuntimeError(
            f"Could not find '{executable}' on PATH. Activate the environment "
            "containing the dbCAN standalone installation, or pass --dbcan-cmd."
        )

    dbcan_out = output_dir / "dbCAN2_run"
    dbcan_out.mkdir(parents=True, exist_ok=True)
    command = [
        program, str(genome), "prok",
        "--out_dir", str(dbcan_out),
        "--db_dir", str(db_dir),
        "--tools", "all",
        "--cluster",
        "--cgc_dis", "2",
        "--cgc_sig_genes", "all",
        "--dia_cpu", str(threads),
        "--hmm_cpu", str(threads),
        "--dbcan_thread", str(threads),
    ]
    print("Running dbCAN:", " ".join(command), file=sys.stderr)
    subprocess.run(command, check=True)
    return locate_dbcan_output(dbcan_out)


def parse_cgc_rows(cgc_file: Path) -> Dict[str, Set[str]]:
    """Return {family: {CGC IDs}} from dbCAN's standard/raw CGC tabular output.

    The standard dbCAN CGC table uses columns:
    CGC_id, Type, Contig_id, Gene_id, Start, End, Strand, Annotation.
    The parser also accepts whitespace-delimited legacy cgc.out rows.
    """
    family_to_cgcs: Dict[str, Set[str]] = defaultdict(set)
    with cgc_file.open("r", encoding="utf-8", errors="replace") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            fields = line.split("\t") if "\t" in line else line.split()
            if len(fields) < 8:
                continue
            if fields[0].strip().lower() in {"cgc_id", "cgcid"}:
                continue

            cgc_id = fields[0].strip()
            feature_type = fields[1].strip().lower()
            annotation = fields[7].strip()
            if not cgc_id or "cazyme" not in feature_type:
                continue

            families = {m.group(0).upper() for m in FAMILY_PATTERN.finditer(annotation)}
            if not families:
                continue
            for family in families:
                family_to_cgcs[family].add(cgc_id)

    if not family_to_cgcs:
        raise ValueError(
            f"No CAZyme family entries were parsed from {cgc_file}. "
            "Confirm that this is a dbCAN cgc_standard.out/cgc.out file with "
            "CAZyme records in the Type column and family labels in Annotation."
        )
    return family_to_cgcs


def write_csv(family_to_cgcs: Dict[str, Set[str]], out_csv: Path) -> List[dict]:
    rows = []
    for family in sorted(family_to_cgcs, key=lambda x: (CATEGORY_ORDER.index(category_for_family(x)) if category_for_family(x) in CATEGORY_ORDER else 99, x)):
        category = category_for_family(family)
        rows.append({
            "Source_entry": len(rows) + 1,
            "CAZyme_group": CATEGORY_NAMES.get(category, "Other"),
            "Family": family,
            "Number_of_CGCs": len(family_to_cgcs[family]),
        })

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["Source_entry", "CAZyme_group", "Family", "Number_of_CGCs"])
        writer.writeheader()
        writer.writerows(rows)
    return rows


def write_xlsx(rows: Sequence[dict], out_xlsx: Path) -> None:
    try:
        import xlsxwriter
    except ImportError as exc:
        raise RuntimeError("Install XlsxWriter to create the Excel output: pip install XlsxWriter") from exc

    out_xlsx.parent.mkdir(parents=True, exist_ok=True)
    workbook = xlsxwriter.Workbook(str(out_xlsx))
    header_fmt = workbook.add_format({"bold": True, "font_color": "white", "bg_color": "#24476B", "border": 1, "text_wrap": True})
    integer_fmt = workbook.add_format({"num_format": "0", "align": "center"})
    note_fmt = workbook.add_format({"text_wrap": True, "valign": "top"})

    sheet = workbook.add_worksheet("CGC_Family_Counts")
    headers = ["Source_entry", "CAZyme_group", "Family", "Number_of_CGCs"]
    for col, value in enumerate(headers):
        sheet.write(0, col, value, header_fmt)
    for row_idx, row in enumerate(rows, start=1):
        sheet.write_number(row_idx, 0, row["Source_entry"], integer_fmt)
        sheet.write(row_idx, 1, row["CAZyme_group"])
        sheet.write(row_idx, 2, row["Family"])
        sheet.write_number(row_idx, 3, row["Number_of_CGCs"], integer_fmt)
    sheet.set_column("A:A", 13)
    sheet.set_column("B:B", 34)
    sheet.set_column("C:C", 14)
    sheet.set_column("D:D", 18)
    sheet.freeze_panes(1, 0)
    sheet.autofilter(0, 0, len(rows), len(headers) - 1)

    summary = workbook.add_worksheet("Category_Summary")
    summary_headers = ["CAZyme_group", "Source_entries", "Distinct_family_labels", "Sum_family_level_CGC_counts"]
    for col, value in enumerate(summary_headers):
        summary.write(0, col, value, header_fmt)
    by_category = defaultdict(list)
    for row in rows:
        by_category[row["CAZyme_group"]].append(row)
    for row_idx, category in enumerate(CATEGORY_NAMES.values(), start=1):
        group_rows = by_category.get(category, [])
        summary.write(row_idx, 0, category)
        summary.write_number(row_idx, 1, len(group_rows), integer_fmt)
        summary.write_number(row_idx, 2, len({r["Family"] for r in group_rows}), integer_fmt)
        summary.write_number(row_idx, 3, sum(r["Number_of_CGCs"] for r in group_rows), integer_fmt)
    summary.set_column("A:A", 36)
    summary.set_column("B:D", 26)
    summary.freeze_panes(1, 0)
    summary.merge_range(len(CATEGORY_NAMES) + 3, 0, len(CATEGORY_NAMES) + 4, 3,
                        "Family_CGC_associations is the sum of family-level counts, not a count of unique CGCs. A CGC may contain more than one CAZyme family.", note_fmt)

    workbook.close()


def write_plot(rows: Sequence[dict], out_png: Path) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError("Install matplotlib to create the distribution figure: pip install matplotlib") from exc

    if not rows:
        raise ValueError("No family rows available for plotting")

    # Separate panels preserve readability when numerous CAZyme families are present.
    category_order = list(CATEGORY_NAMES.values())
    groups = {category: [r for r in rows if r["CAZyme_group"] == category] for category in category_order}
    groups = {k: sorted(v, key=lambda x: (x["Number_of_CGCs"], x["Family"])) for k, v in groups.items() if v}
    fig_height = max(5.5, sum(max(1.8, 0.30 * len(values) + 0.8) for values in groups.values()))
    fig, axes = plt.subplots(nrows=len(groups), ncols=1, figsize=(11, fig_height), squeeze=False)
    for ax, (category, values) in zip(axes[:, 0], groups.items()):
        labels = [r["Family"] for r in values]
        counts = [r["Number_of_CGCs"] for r in values]
        ax.barh(labels, counts)
        ax.set_title(category, loc="left", fontsize=11, fontweight="bold")
        ax.set_xlabel("Number of CGCs")
        ax.set_ylabel("CAZyme family")
        ax.grid(axis="x", linestyle=":", alpha=0.45)
        ax.set_axisbelow(True)
        for y, count in enumerate(counts):
            ax.text(count, y, f" {count}", va="center", fontsize=8)
    fig.suptitle("CAZyme family distribution across gene clusters in Paenibacillus alvei JR949", fontsize=14, fontweight="bold", y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.985))
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run dbCAN and summarize CAZyme gene-cluster family counts.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--genome", type=Path, help="Prokaryotic genome/contig FASTA; runs dbCAN CLI first.")
    source.add_argument("--cgc-file", type=Path, help="Existing dbCAN cgc_standard.out/cgc.out file.")
    parser.add_argument("--db-dir", type=Path, help="dbCAN database directory; required with --genome.")
    parser.add_argument("--out-dir", type=Path, default=Path("results"), help="Directory for CSV, XLSX and PNG outputs.")
    parser.add_argument("--threads", type=int, default=8, help="CPU threads for dbCAN (default: 8).")
    parser.add_argument("--dbcan-cmd", default="run_dbcan", help="dbCAN CLI executable (default: run_dbcan).")
    args = parser.parse_args()

    if args.threads < 1:
        parser.error("--threads must be at least 1")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.genome:
        if args.db_dir is None:
            parser.error("--db-dir is required when --genome is used")
        cgc_file = run_dbcan(args.genome.resolve(), args.db_dir.resolve(), args.out_dir.resolve(), args.threads, args.dbcan_cmd)
    else:
        if not args.cgc_file.is_file():
            parser.error(f"CGC file does not exist: {args.cgc_file}")
        cgc_file = args.cgc_file

    family_to_cgcs = parse_cgc_rows(cgc_file)
    rows = write_csv(family_to_cgcs, args.out_dir / "cazyme_family_counts.csv")
    write_xlsx(rows, args.out_dir / "cgc_family_counts.xlsx")
    write_plot(rows, args.out_dir / "cazyme_distribution.png")

    print(f"CGC input: {cgc_file}")
    print(f"Distinct CAZyme families: {len(rows)}")
    print(f"Output files written to: {args.out_dir.resolve()}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, NotADirectoryError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
