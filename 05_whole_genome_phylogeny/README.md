# Whole-genome phylogenetic analysis of *Paenibacillus alvei* JR949

## Overview

This directory presents the whole-genome-based phylogenetic analysis of *Paenibacillus alvei* JR949 reported in the study. The tree was generated using the MicroScope server from pairwise genome distances, followed by the neighbor-joining (NJ) method.

The supplied NJ tree contains **21 genome tips, including JR949**. It shows JR949 as the closest member of the compared set to the type strain *P. alvei* DSM 29. The five *P. alvei* strains represented in the tree form a single clade, with *P. dendritiformis* C454 positioned as the closest non-*alvei* species in the supplied comparison.

## Tree figure

![Whole-genome neighbor-joining tree](results/whole_genome_neighbor_joining_tree.png)

The publication-style figure above preserves the strain labels and the 0.050 branch-length scale shown in the supplied image. A second rendering, based on the supplied SVG export, is included as `results/microscope_tree_export.png`; it retains the branch-length annotations and the additional cluster labels present in that export.

## Analysis workflow

1. Pairwise genome distances were obtained for the JR949 genome and related *Paenibacillus* genomes.
2. The closely related genome set was selected using pairwise genome distance, as described in the study.
3. A whole-genome phylogenetic tree was constructed with the neighbor-joining algorithm on the MicroScope server.
4. The tree, pairwise-distance data, and distance matrix were exported and curated for this repository.
5. The accompanying Python helper validates the taxon labels between the pairwise-distance table and Newick tree, ranks the supplied distances relative to JR949, and writes a portable Newick copy with underscore-separated labels.

Tree construction is represented by the MicroScope-generated results supplied in this directory.

## Key findings

- *P. alvei* JR949 and the type strain *P. alvei* DSM 29 form a sister pair in the NJ tree.
- The pairwise genome distance between JR949 and DSM 29 is **0.0243151**, the smallest distance among the supplied comparators.
- The other *P. alvei* genomes represented are B-LR1, A6-6i-x, and TS-15. Together with JR949 and DSM 29, they form one *P. alvei* clade.
- *P. dendritiformis* C454 is the nearest non-*alvei* comparator in the supplied pairwise-distance table (distance **0.240784**).

See [`results_summary.md`](results_summary.md) for the ranked distances and data checks, and [`METHODS.md`](METHODS.md) for a concise description of the workflow.
