# Results summary: whole-genome phylogeny of *Paenibacillus alvei* JR949

## Tree composition and topology

The supplied Newick tree and labelled tree figure contain **21 terminal genomes**, including *P. alvei* JR949. Five *P. alvei* strains are present: JR949, DSM 29, A6-6i-x, TS-15, and B-LR1.

The NJ topology places *P. alvei* JR949 and the type strain DSM 29 as an immediate sister pair. The other three *P. alvei* strains form a neighbouring subclade, and all five *P. alvei* strains occur within one broader clade. *P. dendritiformis* C454 forms the closest non-*alvei* comparison in the supplied tree and distance data.

## Pairwise distance ranking relative to JR949

The following values are taken directly from `results/pairwise_genome_distances.tsv` and sorted in ascending order. The complete ranking of all 20 comparators is provided in `results/jr949_pairwise_distance_ranking.csv`.

| Rank | Comparator genome | Pairwise distance |
|---:|---|---:|
| 1 | *Paenibacillus alvei* DSM 29 | 0.0243151 |
| 2 | *Paenibacillus alvei* B-LR1 | 0.119313 |
| 3 | *Paenibacillus alvei* A6-6i-x | 0.122089 |
| 4 | *Paenibacillus alvei* TS-15 | 0.123354 |
| 5 | *Paenibacillus dendritiformis* C454 | 0.240784 |

DSM 29 is therefore the closest comparator to JR949 by the supplied pairwise-distance values. The closest non-*alvei* comparator is *P. dendritiformis* C454.

## Interpretation

The tree topology supports the close relationship between JR949 and *P. alvei* DSM 29. The grouping of the five *P. alvei* strains in one clade is consistent with their species-level grouping, while *P. dendritiformis* C454 is the closest non-*alvei* lineage in this set.

## Data checks and qualifications

- The pairwise-distance file contains 231 comparisons, corresponding to the 21 named genomes including self-comparisons.
- The strain-labelled Newick file contains 21 leaves, and its leaf labels match the 21 genome names in the pairwise-distance file after removal of the trailing numeric taxonomy identifiers.
- The pairwise-distance table ranks B-LR1 ahead of A6-6i-x and TS-15 for similarity to JR949. The manuscript narrative describes the order after DSM 29 as A6-6i-x, TS-15, and B-LR1. The ranking table in this portfolio preserves the supplied numeric distances without changing them; this ordering difference is recorded for source reconciliation.
- The supplied square distance matrix contains an additional `outgroup` row and column with values of 1.0. This label is not present as a tip in the supplied 21-leaf Newick tree or in the 21-genome pairwise-distance table. It is retained in the source matrix, but is not counted as a genome in the tree summary.
- The supplied tree does not display bootstrap values or other numerical node-support estimates. No node-support values are inferred or reported here.
