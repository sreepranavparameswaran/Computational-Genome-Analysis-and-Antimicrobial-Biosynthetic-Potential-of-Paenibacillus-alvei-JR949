# COG Functional Classification

## 1. Analysis overview

COG functional classification of the *Paenibacillus alvei* JR949 genome was performed using eggNOG-mapper through its command-line interface.

| Parameter | Result |
|---|---|
| Organism | *Paenibacillus alvei* JR949 |
| Genome record | `WGS JABFOR01.1` |
| Analysis tool | eggNOG-mapper CLI |
| Input | JR949 protein sequences |
| CDS considered | 5,690 |
| CDS assigned to at least one COG category | 5,195 |
| CDS classified | **91.30%** |

A total of 5,195 of the 5,690 CDS (91.30%) were assigned to at least one COG functional category.

## 2. Distribution of COG functional categories

The table reports the number and percentage of CDS assigned to each COG category. Percentages are calculated relative to the 5,690 CDS considered.

| COG process | Category | Functional description | CDS | Percentage |
|---|:---:|---|---:|---:|
| Cellular processes and signaling | D | Cell cycle control, cell division, chromosome partitioning | 56 | 0.98% |
| Cellular processes and signaling | M | Cell wall/membrane/envelope biogenesis | 247 | 4.34% |
| Cellular processes and signaling | N | Cell motility | 98 | 1.72% |
| Cellular processes and signaling | O | Posttranslational modification, protein turnover, chaperones | 120 | 2.11% |
| Cellular processes and signaling | T | Signal transduction mechanisms | 275 | 4.83% |
| Cellular processes and signaling | U | Intracellular trafficking, secretion, and vesicular transport | 63 | 1.11% |
| Cellular processes and signaling | V | Defense mechanisms | 143 | 2.51% |
| Cellular processes and signaling | W | Extracellular structures | 3 | 0.05% |
| Cellular processes and signaling | Z | Cytoskeleton | 3 | 0.05% |
| Information storage and processing | A | RNA processing and modification | 1 | 0.02% |
| Information storage and processing | B | Chromatin structure and dynamics | 1 | 0.02% |
| Information storage and processing | J | Translation, ribosomal structure and biogenesis | 221 | 3.88% |
| Information storage and processing | K | Transcription | 512 | 9.00% |
| Information storage and processing | L | Replication, recombination and repair | 254 | 4.46% |
| Metabolism | C | Energy production and conversion | 215 | 3.78% |
| Metabolism | E | Amino acid transport and metabolism | 427 | 7.50% |
| Metabolism | F | Nucleotide transport and metabolism | 116 | 2.04% |
| Metabolism | G | Carbohydrate transport and metabolism | 434 | 7.63% |
| Metabolism | H | Coenzyme transport and metabolism | 149 | 2.62% |
| Metabolism | I | Lipid transport and metabolism | 146 | 2.57% |
| Metabolism | P | Inorganic ion transport and metabolism | 295 | 5.18% |
| Metabolism | Q | Secondary metabolites biosynthesis, transport and catabolism | 187 | 3.29% |
| Poorly characterized | S | Function unknown | 1,623 | 28.52% |

**Note:** A CDS may be assigned to more than one COG category. Therefore, category counts are not mutually exclusive and should not be summed to obtain the number of unique classified CDS.

## 3. Main observations

- The largest reported category was **S (Function unknown)**, containing 1,623 CDS (28.52%).
- Among categories with a defined functional description, **K (Transcription)** had the highest count, with 512 CDS (9.00%).
- Other highly represented categories included **G (Carbohydrate transport and metabolism)** with 434 CDS (7.63%), **E (Amino acid transport and metabolism)** with 427 CDS (7.50%), and **P (Inorganic ion transport and metabolism)** with 295 CDS (5.18%).
- The secondary-metabolite category, **Q**, contained 187 CDS (3.29%).

These observations describe the distribution of COG functional categories assigned to the JR949 genome.

## 4. Data interpretation and counting

The analysis identified 5,195 CDS classified in at least one COG category out of 5,690 CDS (91.30%). A single CDS can have multiple category assignments; therefore, the total number of category assignments can exceed the number of unique classified CDS.

## 5. Method and output

- **Analysis tool:** eggNOG-mapper command-line interface (`emapper.py`).
- **Input:** JR949 protein FASTA sequences.
- **Functional classification:** eggNOG orthology assignment and COG category annotation.
- **Output:** eggNOG-mapper annotation results, COG category summary and category distribution.

