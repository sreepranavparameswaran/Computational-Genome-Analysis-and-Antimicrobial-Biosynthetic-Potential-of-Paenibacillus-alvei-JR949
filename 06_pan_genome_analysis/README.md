# Pan-genome analysis of *Paenibacillus alvei* JR949

## Overview
This directory documents the five-strain comparative pan-genome analysis of *P. alvei* JR949 and strains A6-6i-x, TS-15, B-LR1 and DSM 29. The original analysis described in the paper was performed using the MicroScope platform and its MICFAM gene-family framework (SiLiX single-linkage clustering).

## Analysis parameters
Two MICFAM threshold configurations are reported in the supplied materials:
- **80/80:** 80% amino-acid identity and 80% alignment coverage.
- **50/80:** 50% amino-acid identity and 80% alignment coverage.

The supplied figure/table corresponds to the 80/80 summary: 12,495 pan-genome families (31,194 genes), 3,269 core families (16,481 genes), and 9,226 variable families (14,713 genes). The manuscript text separately reports 50/80 results: 10,263 pan-genome families (30,572 genes), 3,335 core families (19,794 genes), and 6,928 variable families (10,778 genes).

## Directory contents
- `results/pan_core_variable_summary.csv`: 80/80 family and gene totals.
- `results/pan_core_variable_summary_50_80.csv`: 50/80 totals transcribed from manuscript text.
- `results/strain_level_gene_counts_80_80.csv`: per-strain gene partitions from the supplied table.
- `results/jr949_specific_genes_50_80.csv`: JR949-specific gene count reported for 50/80.
- `results/comparative_synteny_table.csv`: comparative synteny/BBH metrics from the supplied report.
- `results/*.png`: reproducible visual summaries of the tabulated counts.
- `scripts/summarize_pan_genome.py`: script to regenerate the plots from the CSV files.

## Interpretation
Under 80/80, JR949 has 986 strain-specific CDS (17.241% of its CDS complement). Under 50/80, the manuscript reports 769 JR949-specific genes. These are parameter-dependent results and should not be mixed.

## Method
MICFAM families are formed by single-linkage clustering of homologous proteins meeting the selected amino-acid identity and alignment-coverage thresholds. A family represented in all five genomes is assigned to the core genome. Families represented in fewer than all five genomes, plus singletons, belong to the variable genome. The pan-genome is the union of core and variable components. Artefact CDS/families are excluded according to the MicroScope procedure.

Five *Paenibacillus alvei* genomes were compared: JR949, A6-6i-x (GCA_000442535.1), TS-15 (GCA_000442555.1), B-LR1 (GCA_900519125.1), and DSM 29 (GCA_000293805.1).

The original analysis used the MicroScope server. Protein-coding genes were grouped into MicroScope gene families (MICFAM) using SiLiX, which implements single-linkage clustering of homologous sequences. Two threshold sets are described in the supplied materials: 80% amino-acid identity/80% alignment coverage (80/80) and 50% identity/80% coverage (50/80).

A MICFAM represented in all five genomes is classified as core. A MICFAM represented in one to four genomes is variable. Singletons are included in the variable component. Pan-genome = core + variable. Artefact CDS and affected families are excluded by the MicroScope workflow.

For family counts, each MICFAM contributes one. For gene counts, the contribution is the number of genes assigned to the family; singletons contribute one. The supplied data include both family-level and gene-level totals.
