#!/usr/bin/env python3

from pathlib import Path
import argparse
import pandas as pd
import matplotlib.pyplot as plt

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--results-dir", default="results")
    args = p.parse_args()
    d = Path(args.results_dir)
    comp = pd.read_csv(d / "pan_core_variable_summary.csv")
    fig, ax = plt.subplots(figsize=(9, 5.2))
    x = range(len(comp)); w = 0.36
    ax.bar([i-w/2 for i in x], comp["Families"], w, label="Families")
    ax.bar([i+w/2 for i in x], comp["Genes"], w, label="Genes")
    ax.set_xticks(list(x), comp["Component"])
    ax.set_ylabel("Count"); ax.set_title("Pan-, core- and variable-genome composition (80/80)")
    ax.legend(); ax.grid(axis="y", alpha=.25); fig.tight_layout()
    fig.savefig(d / "pan_core_variable_composition.png", dpi=300); plt.close(fig)

    s = pd.read_csv(d / "strain_level_gene_counts_80_80.csv")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    x = range(len(s))
    ax.bar(list(x), s["Core_CDS"], label="Core CDS")
    ax.bar(list(x), s["Variable_CDS"], bottom=s["Core_CDS"], label="Variable CDS")
    ax.set_xticks(list(x), ["JR949", "A6-6i-x", "TS-15", "B-LR1", "DSM 29"])
    ax.set_ylabel("CDS count"); ax.set_title("Core and variable CDS distribution by strain (80/80)")
    ax.legend(); ax.grid(axis="y", alpha=.25); fig.tight_layout()
    fig.savefig(d / "strain_gene_partition.png", dpi=300); plt.close(fig)

if __name__ == "__main__":
    main()
