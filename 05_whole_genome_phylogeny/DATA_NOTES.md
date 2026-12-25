# Source data notes

## Curated source files

- `results/species_tree_microscope_original.nwk`: strain-labelled Newick export. This is the primary tree source used for validation.
- `results/microscope_tree_export.svg`: supplied SVG tree export, retained unchanged.
- `results/pairwise_genome_distances.tsv`: supplied pairwise-distance table, retained unchanged.
- `results/pairwise_distance_matrix.tsv`: supplied square distance matrix, retained unchanged.
- `results/whole_genome_neighbor_joining_tree.webp`: supplied publication-style tree image, retained unchanged.

## Curated and generated files

- `results/whole_genome_neighbor_joining_tree.png`: PNG conversion of the supplied WebP tree figure.
- `results/microscope_tree_export.png`: white-background PNG rendering of the supplied SVG.
- `results/species_tree_portable.nwk`: portable Newick copy generated from the strain-labelled tree, with spaces in leaf labels replaced by underscores. Branch lengths and topology are retained.
- `results/jr949_pairwise_distance_ranking.csv`: distance ranking generated from the supplied pairwise-distance table using `scripts/summarize_phylogeny.py`.

## Source consistency checks

1. `species-tree.nwk` and `species-tree (2).nwk` supplied as uploads contain the same strain-labelled tree. Only one canonical copy is retained here.
2. The supplied ID-only Newick file uses repeated numeric identifiers for different strain tips, so it is not used as the primary tree representation. The strain-labelled Newick file avoids that ambiguity.
3. The manuscript narrative orders the three non-type *P. alvei* comparators as A6-6i-x, TS-15, then B-LR1 after DSM 29. The numerical pairwise-distance file instead places B-LR1 (0.119313) ahead of A6-6i-x (0.122089) and TS-15 (0.123354). Values are reproduced as supplied, with no attempt to reconcile the discrepancy by changing the data.
4. The square matrix contains an `outgroup` row and column fixed at a distance of 1.0. This entry is not represented in the pairwise-distance table or the supplied 21-tip Newick tree.
5. The supplied files do not include bootstrap or other node-support values. These have not been added.
6. The manuscript method description refers to 21 selected genomes. The supplied pairwise-distance file and strain-labelled Newick tree each enumerate 21 named genomes total, including JR949. This portfolio reports the count present in those supplied result files (21 total, JR949 included). If the manuscript wording intended 21 reference genomes in addition to JR949, that additional genome is not represented in the supplied tree or distance table.
