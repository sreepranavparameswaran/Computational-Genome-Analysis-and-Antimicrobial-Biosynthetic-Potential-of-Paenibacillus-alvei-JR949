#!/usr/bin/env python3

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class Hit:
    target: str
    target_length: int
    query: str
    query_length: int
    i_evalue: float
    hmm_from: int
    hmm_to: int
    ali_from: int
    ali_to: int

    @property
    def hmm_coverage(self) -> float:
        return max(0, self.hmm_to - self.hmm_from + 1) / self.target_length

    @property
    def query_span(self) -> int:
        return max(0, self.ali_to - self.ali_from + 1)

    def output_fields(self) -> List[str]:
        return [
            self.target, str(self.target_length), self.query, str(self.query_length),
            f"{self.i_evalue:.3g}", str(self.hmm_from), str(self.hmm_to),
            str(self.ali_from), str(self.ali_to), f"{self.hmm_coverage:.6f}",
        ]


def parse_domtblout(path: Path) -> List[Hit]:
    hits: List[Hit] = []
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split()
            if len(fields) < 22:
                continue
            try:
                hits.append(Hit(
                    target=fields[0],
                    target_length=int(fields[2]),
                    query=fields[3],
                    query_length=int(fields[5]),
                    i_evalue=float(fields[12]),
                    hmm_from=int(fields[15]),
                    hmm_to=int(fields[16]),
                    ali_from=int(fields[17]),
                    ali_to=int(fields[18]),
                ))
            except (ValueError, IndexError) as exc:
                raise ValueError(f"Could not parse HMMER domtblout line {line_number}: {exc}") from exc
    return hits


def remove_overlapping_hits(hits: List[Hit], overlap_fraction: float = 0.50) -> List[Hit]:
    """For each protein, keep the lower-E-value hit for strongly overlapping domains."""
    by_query = {}
    for hit in hits:
        by_query.setdefault(hit.query, []).append(hit)

    retained: List[Hit] = []
    for query_hits in by_query.values():
        selected: List[Hit] = []
        for candidate in sorted(query_hits, key=lambda h: (h.ali_from, h.ali_to, h.i_evalue)):
            overlaps = []
            for existing in selected:
                overlap = max(0, min(candidate.ali_to, existing.ali_to) - max(candidate.ali_from, existing.ali_from) + 1)
                if overlap and (overlap / max(1, candidate.query_span) > overlap_fraction or
                                overlap / max(1, existing.query_span) > overlap_fraction):
                    overlaps.append(existing)
            if not overlaps:
                selected.append(candidate)
                continue
            best = min([candidate] + overlaps, key=lambda h: h.i_evalue)
            selected = [h for h in selected if h not in overlaps]
            selected.append(best)
        retained.extend(selected)
    return retained


def main() -> int:
    parser = argparse.ArgumentParser(description="Filter dbCAN hmmscan domain hits.")
    parser.add_argument("input_file", type=Path, help="HMMER --domtblout file")
    parser.add_argument("eval", nargs="?", type=float, default=1e-15, help="Maximum independent-domain E-value (default: 1e-15)")
    parser.add_argument("coverage", nargs="?", type=float, default=0.35, help="Minimum HMM model coverage (default: 0.35)")
    args = parser.parse_args()
    if not args.input_file.is_file():
        parser.error(f"Input file not found: {args.input_file}")
    if args.coverage < 0 or args.coverage > 1:
        parser.error("coverage must be between 0 and 1")

    hits = parse_domtblout(args.input_file)
    non_overlapping = remove_overlapping_hits(hits)
    retained = [h for h in non_overlapping if h.i_evalue <= args.eval and h.hmm_coverage >= args.coverage]
    for hit in sorted(retained, key=lambda h: (h.query, h.ali_from, h.target)):
        print("\t".join(hit.output_fields()))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
