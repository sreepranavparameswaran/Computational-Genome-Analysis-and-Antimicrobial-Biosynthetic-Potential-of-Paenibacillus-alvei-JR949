# CAZyme Gene Cluster Family Counts: *Paenibacillus alvei* JR949

## Dataset overview

The supplied supplementary table reports the number of CAZyme gene clusters (CGCs) associated with individual CAZyme families in seven groups. It contains 70 source entries representing 69 distinct family labels because `GH39` occurs twice in the supplied GH section.

| CAZyme group | Source entries | Distinct family labels | Sum of family-level CGC counts |
|---|---:|---:|---:|
| Glycoside hydrolases (GH) | 34 | 33 | 73 |
| Glycosyltransferases (GT) | 10 | 10 | 98 |
| Carbohydrate-binding molecules (CBM) | 11 | 11 | 35 |
| Carbohydrate esterases (CE) | 8 | 8 | 34 |
| Auxiliary activities (AA) | 3 | 3 | 9 |
| Polysaccharide lyases (PL) | 3 | 3 | 4 |
| Surface-layer homology domain (SLH) | 1 | 1 | 2 |

The sum column is the sum of counts across individual family rows. It is **not** a count of unique CGCs because a single CGC can encode genes belonging to multiple CAZyme families.

## Family-level observations

- The largest reported family-level count is `GT2` (62 CGCs), followed by `GT4` (17 CGCs) and `GH18` (13 CGCs).
- Within the GH group, `GH109` is reported in 8 CGCs and `GH13` in 6 CGCs.
- Within the CBM group, `CBM32` is reported in 10 CGCs and `CBM50` in 9 CGCs.
- The CE group includes `CE4` (11 CGCs), `CE1` (7 CGCs), and `CE10` (6 CGCs).

## Source-data handling

The CSV and Excel workbook retain the family labels and counts as supplied. `GH39` appears twice in the original supplementary table, with a reported value of 1 for each entry. Both source entries have been retained rather than silently consolidated. In `cgc_family_counts.xlsx`, the source rows are available in `CGC_Family_Counts`, and the category-level summary is in `Category_Summary`.

## Computational workflow

The accompanying `cazyme_identification.py` script provides a command-line workflow for running the legacy dbCAN standalone interface on a prokaryotic genome and summarizing dbCAN CGC output. It also supports processing an existing `cgc_standard.out` or `cgc.out` file. The summary counts from a raw CGC output are calculated as the number of distinct CGC identifiers containing each CAZyme family.

The supplied supplementary table is the source of the static counts distributed in this directory. The raw dbCAN CGC output used to generate that supplementary table was not included with the files supplied for this directory, so the static count artifacts are preserved as supplied while the script is provided for reproducible processing of raw dbCAN output.
