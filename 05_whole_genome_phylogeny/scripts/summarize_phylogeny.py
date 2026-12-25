#!/usr/bin/env python3
"""Summarize JR949 pairwise genome distances and validate a MicroScope NJ tree.

This helper does not reconstruct the neighbor-joining tree. The tree itself was
created using the MicroScope server. This script reads the supplied pairwise
-distance table and Newick export, ranks the taxa relative to JR949, checks the
leaf set, and writes a portable underscore-labelled Newick copy.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple


@dataclass
class Node:
    label: str = ""
    branch_length: Optional[str] = None
    children: List["Node"] = field(default_factory=list)


class NewickParser:
    """Small Newick parser that preserves unquoted multi-word labels."""

    def __init__(self, text: str):
        self.text = text.strip()
        self.pos = 0

    def parse(self) -> Node:
        node = self._subtree()
        self._skip_ws()
        if self.pos < len(self.text) and self.text[self.pos] == ";":
            self.pos += 1
        self._skip_ws()
        if self.pos != len(self.text):
            raise ValueError(f"Unexpected Newick text at character {self.pos}")
        return node

    def _skip_ws(self) -> None:
        while self.pos < len(self.text) and self.text[self.pos].isspace():
            self.pos += 1

    def _subtree(self) -> Node:
        self._skip_ws()
        node = Node()
        if self.pos < len(self.text) and self.text[self.pos] == "(":
            self.pos += 1
            while True:
                node.children.append(self._subtree())
                self._skip_ws()
                if self.pos >= len(self.text):
                    raise ValueError("Unexpected end of Newick inside child list")
                token = self.text[self.pos]
                if token == ",":
                    self.pos += 1
                    continue
                if token == ")":
                    self.pos += 1
                    break
                raise ValueError(f"Expected ',' or ')' at character {self.pos}")
            node.label = self._read_label()
        else:
            node.label = self._read_label()
            if not node.label:
                raise ValueError(f"Empty leaf label at character {self.pos}")
        self._skip_ws()
        if self.pos < len(self.text) and self.text[self.pos] == ":":
            self.pos += 1
            start = self.pos
            while self.pos < len(self.text) and self.text[self.pos] not in ",);":
                self.pos += 1
            value = self.text[start:self.pos].strip()
            if not value:
                raise ValueError("Missing branch length")
            float(value)  # Validate numeric branch length.
            node.branch_length = value
        return node

    def _read_label(self) -> str:
        self._skip_ws()
        start = self.pos
        while self.pos < len(self.text) and self.text[self.pos] not in ":,);":
            self.pos += 1
        return self.text[start:self.pos].strip()


def collect_leaves(node: Node) -> List[str]:
    if not node.children:
        return [node.label]
    leaves: List[str] = []
    for child in node.children:
        leaves.extend(collect_leaves(child))
    return leaves


def format_newick(node: Node, portable: bool = False) -> str:
    if node.children:
        label = "(" + ",".join(format_newick(child, portable) for child in node.children) + ")"
        if node.label:
            label += node.label.replace(" ", "_") if portable else node.label
    else:
        label = node.label.replace(" ", "_") if portable else node.label
    if node.branch_length is not None:
        label += ":" + node.branch_length
    return label


def clean_taxon_label(value: str) -> str:
    """Remove a trailing numeric taxonomy identifier from pairwise labels."""
    return re.sub(r"\s+\d+$", "", value.strip())


def read_pairwise(path: Path) -> Tuple[List[dict], set]:
    records = []
    taxa = set()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        for line_no, row in enumerate(reader, start=1):
            if not row:
                continue
            if len(row) != 5:
                raise ValueError(f"Expected 5 tab-separated columns at line {line_no}; found {len(row)}")
            name1, name2, count1, count2, distance = [field.strip() for field in row]
            try:
                n1, n2, dist = int(count1), int(count2), float(distance)
            except ValueError as exc:
                raise ValueError(f"Invalid numeric field at line {line_no}: {row}") from exc
            records.append({"name1": name1, "name2": name2, "count1": n1,
                            "count2": n2, "distance": dist})
            taxa.add(clean_taxon_label(name1))
            taxa.add(clean_taxon_label(name2))
    return records, taxa


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairwise", type=Path, required=True,
                        help="MicroScope pairwise-genome-distance TSV (5 columns, no header)")
    parser.add_argument("--newick", type=Path, required=True,
                        help="Strain-labelled Newick tree exported from MicroScope")
    parser.add_argument("--outdir", type=Path, default=Path("results"))
    parser.add_argument("--query", default="Paenibacillus alvei JR949",
                        help="Query strain label to rank against other genomes")
    args = parser.parse_args()

    if not args.pairwise.is_file():
        parser.error(f"Pairwise file not found: {args.pairwise}")
    if not args.newick.is_file():
        parser.error(f"Newick file not found: {args.newick}")

    args.outdir.mkdir(parents=True, exist_ok=True)
    records, pairwise_taxa = read_pairwise(args.pairwise)
    query_matches = [t for t in pairwise_taxa if args.query.lower() in t.lower()]
    if len(query_matches) != 1:
        raise ValueError(f"Expected one query match for {args.query!r}; found: {query_matches}")
    query_taxon = query_matches[0]

    ranking = []
    for record in records:
        taxon1 = clean_taxon_label(record["name1"])
        taxon2 = clean_taxon_label(record["name2"])
        if taxon1 == query_taxon and taxon2 == query_taxon:
            continue
        if taxon1 == query_taxon:
            other = taxon2
            query_count, other_count = record["count1"], record["count2"]
        elif taxon2 == query_taxon:
            other = taxon1
            query_count, other_count = record["count2"], record["count1"]
        else:
            continue
        ranking.append({"rank": 0, "comparison_genome": other,
                        "pairwise_distance": record["distance"],
                        "query_source_count": query_count,
                        "comparison_source_count": other_count})

    ranking.sort(key=lambda row: row["pairwise_distance"])
    for index, row in enumerate(ranking, start=1):
        row["rank"] = index

    csv_path = args.outdir / "jr949_pairwise_distance_ranking.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        fields = ["rank", "comparison_genome", "pairwise_distance",
                  "query_source_count", "comparison_source_count"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(ranking)

    newick_text = args.newick.read_text(encoding="utf-8-sig")
    tree = NewickParser(newick_text).parse()
    tree_taxa = set(collect_leaves(tree))
    missing_from_tree = sorted(pairwise_taxa - tree_taxa)
    missing_from_pairwise = sorted(tree_taxa - pairwise_taxa)
    if missing_from_tree or missing_from_pairwise:
        raise ValueError(
            "Taxon mismatch between pairwise file and tree. "
            f"Missing from tree: {missing_from_tree}; missing from pairwise file: {missing_from_pairwise}"
        )

    portable_path = args.outdir / "species_tree_portable.nwk"
    portable_path.write_text(format_newick(tree, portable=True) + ";\n", encoding="utf-8")

    print(f"Pairwise records read: {len(records)}")
    print(f"Unique genomes: {len(pairwise_taxa)}")
    print(f"Tree leaves validated: {len(tree_taxa)}")
    print(f"JR949 comparisons ranked: {len(ranking)}")
    print(f"Wrote: {csv_path}")
    print(f"Wrote: {portable_path}")
    print("Note: the neighbor-joining tree itself is not reconstructed by this helper.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
