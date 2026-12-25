# Whole-Genome Analysis of *Paenibacillus alvei* JR949

## Project overview

This repository brings together the genome assembly, identification, annotation, functional characterization, comparative genomics, and biosynthetic gene cluster (BGC) analyses of *Paenibacillus alvei* strain JR949.

The project is based on the study:

**Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials**

The work investigated the genomic features and biosynthetic potential of *P. alvei* JR949, a soil-derived bacterial strain that exhibited antimicrobial activity against enteropathogenic *Escherichia coli* (EPEC), *Pseudomonas aeruginosa* PAO1, and methicillin-resistant *Staphylococcus aureus* (MRSA). Whole-genome sequencing and comparative genome mining were used to characterize the strain and investigate its capacity to encode specialized metabolites.

This repository organizes the computational analyses and supporting materials associated with that study. It includes input genome files, analysis scripts, intermediate data, tabulated results, visualizations, and method descriptions.

## Genome and assembly information

The JR949 draft genome was generated from Illumina NextSeq 500 sequencing data and assembled using SPAdes. The published assembly statistics are:

| Feature | Reported value |
|---|---:|
| Genome size | 6,160,913 bp |
| Number of contigs | 143 |
| GC content | 46.2% |
| Coding sequences (CDS) | 5,719 |
| rRNA | 7 |
| tRNA | 37 |
| Miscellaneous RNA | 103 |
| tmRNA | 1 |

**Genome assembly accession:** [GCA_013116635.1](https://www.ncbi.nlm.nih.gov/assembly/GCA_013116635.1/)  
**Whole-genome shotgun project:** [JABFOR000000000](https://www.ncbi.nlm.nih.gov/nuccore/JABFOR000000000)

## Analyses included

The project is divided into the following analysis modules. Each module contains its own results, scripts, figures, tables, or method documentation, as applicable.

### 1. Genome assembly - `genome_assembly/`

Genome assembly of the JR949 Illumina sequencing data using SPAdes. This directory contains the assembly FASTA files, assembly statistics, installation and parameter notes, and the assembly workflow shell script.

### 2. Genome identification - `genome_identification/`

Species-level identification and confirmation of JR949 using ribosomal multilocus sequence typing (rMLST) and digital DNA-DNA hybridization (dDDH). The directory contains the rMLST script and response/results, execution notes, GGDC results, and genome-parts information used for the dDDH comparison with the *P. alvei* type strain DSM 29.

### 3. Genome annotation - `genome_annotation/`

Genome annotation and functional feature exports from the MicroScope platform. The available files include GenBank, GFF and EMBL annotations, nucleotide and protein FASTA sequences, CDS sequences, RNA and repeat sequences, eggNOG-related annotations, and genome visualization/export files.

### 4. COG functional analysis - `COG_analysis/`

Functional classification of protein-coding genes into Clusters of Orthologous Groups (COG) categories. This directory contains the COG classification data, the functional classification summary, a visualization, and a Python workflow script for eggNOG-mapper-based COG analysis.

### 5. CAZyme analysis - `CAZyme_analysis/`

Carbohydrate-active enzyme (CAZyme) characterization using dbCAN2-derived results. The directory contains CAZyme family and carbohydrate-active enzyme gene cluster (CGC) summaries, tabulated family counts, a distribution figure, and Python scripts for the associated annotation/parsing workflow.

### 6. Whole-genome phylogeny - `whole_genome_phylogeny/`

Whole-genome phylogenetic comparison of JR949 with closely related *Paenibacillus* genomes. The published study used pairwise genome distances and a neighbor-joining approach to construct a tree from 21 selected genomes. This directory contains the tree exports, Newick files, pairwise distance data, JR949 distance ranking, supporting notes, and a Python utility for summarizing the phylogenetic data.

The published analysis placed JR949 close to the *P. alvei* type strain DSM 29. The five *P. alvei* strains formed a single clade, with *P. dendritiformis* as the closest species outside that group.

### 7. Pan-genome analysis - `pan_genome_analysis/`

Comparative pan-genome analysis of five *P. alvei* strains: JR949, A6-6i-x, TS-15, B-LR1, and DSM 29. The analysis uses MicroScope gene families (MICFAM), based on SiLiX single-linkage clustering of homologous proteins.

The repository preserves results for both parameter configurations represented in the project materials:

- **80/80:** 80% amino-acid identity and 80% alignment coverage.
- **50/80:** 50% amino-acid identity and 80% alignment coverage.

The directory contains pan-, core-, and variable-genome summaries, strain-level gene counts, comparative synteny data, visualizations, source notes, and a Python script for regenerating summary figures. Results from the two parameter sets are maintained separately.

### 8. BGC prediction and characterization - `BGC_prediction_analysis/`

Prediction and characterization of specialized biosynthetic gene clusters across five *P. alvei* strains using antiSMASH v5.0, with known-cluster comparisons against MIBiG v1.4 and additional NRPS/PKS investigation using SBSPKS v2.

The directory contains the five strain-level GenBank inputs, region-wise BGC GenBank files, JR949 known-BGC and candidate novel-BGC tables, BGC distribution figures, analysis scripts, and result documentation.

The published study reported **104 BGCs across the five strains** and **31 BGCs in JR949**. NRPS was the predominant reported biosynthetic class in JR949. The study identified known-cluster similarities for compounds including paenibactin, paenibacterin, anabaenopeptin NZ857, icosalide A/B, polymyxin, and bicornutin A1/A2. It also described candidate low-similarity or no-similarity clusters, including NRPS, NRPS-T1PKS hybrid, T1PKS, and bacteriocin regions.

### 9. BGC similarity network and distribution - `BGC_similarity_network_and_distribution/`

Comparative BGC analysis using BiG-SCAPE to group BGCs into gene cluster families (GCFs) and construct a sequence-similarity network. This module also contains the Circlize R script and visual outputs used to represent BGC class distribution across the five strains.

The `bigscape/` subdirectory retains the BiG-SCAPE launcher, input BGC GenBank files, genome files, and analysis output, including network and GCF-related results. The `similarity_network/` subdirectory contains the network figures, CORASON-like family comparison figure, BGC class distribution chord diagram, strain-wise distribution plot, and the R script used for the chord diagram.

The study reported 23 GCFs and 45 singleton BGCs across the five strains. JR949 was represented by 10 BGCs assigned to GCFs and 24 singleton BGCs.

## Repository organization

```text
Paenibacillus_alvei_JR949_Genome_Analysis/
├── README.md
├── genome_assembly/
├── genome_identification/
├── genome_annotation/
├── COG_analysis/
├── CAZyme_analysis/
├── whole_genome_phylogeny/
├── pan_genome_analysis/
├── BGC_prediction_analysis/
└── BGC_similarity_network_and_distribution/
```

Each analysis directory contains its own supporting files and, where relevant, a dedicated `README.md`, `METHODS.md`, `results_summary.md`, scripts, results, or figures. Refer to the individual module documentation for the corresponding commands, input requirements, parameters, and output descriptions.

## Notes on interpretation

- Genome-mining tools identify biosynthetic potential from genomic sequence data. A predicted BGC or similarity to a known cluster does not, by itself, demonstrate that the corresponding metabolite is produced under a given condition.
- Similarity-based assignments to known BGCs are computational predictions and should be interpreted according to the reported match and similarity evidence.
- Pan-genome results are parameter-dependent. The 80/80 and 50/80 MICFAM results are therefore retained as distinct analyses.
- The repository includes both original analysis outputs and supporting scripts/utilities for parsing, summarizing, or visualizing results. Individual module documentation describes the role of the relevant files.

## Primary publication

Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials. *Current Microbiology, 78*, 1168-1176.

**DOI:** [https://doi.org/10.1007/s00284-021-02393-0](https://doi.org/10.1007/s00284-021-02393-0)

- Received: 14 October 2020
- Accepted: 7 February 2021
- Published online: 22 February 2021
- Issue date: April 2021

[Download citation (RIS/RefMan)](https://citation-needed.springer.com/v2/references/10.1007/s00284-021-02393-0?format=refman&flavour=citation)
