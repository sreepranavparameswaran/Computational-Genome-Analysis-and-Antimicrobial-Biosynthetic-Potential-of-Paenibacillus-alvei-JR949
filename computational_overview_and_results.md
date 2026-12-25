# Overall Results and Technical Summary

## Project overview

This project presents an integrated genome-based characterization of *Paenibacillus alvei* strain JR949, a soil-derived bacterial isolate investigated for its antimicrobial activity and biosynthetic potential. The work combines whole-genome assembly and taxonomic identification with genome annotation, functional classification, comparative genomics, pan-genome analysis, and specialized-metabolite genome mining.

The repository is organized as a practical bioinformatics portfolio. It contains genome and annotation files, analysis outputs, tabulated findings, figures, command-line workflows, Python utilities, R scripts, and method documentation. The individual analysis directories provide the detailed inputs, parameters, commands, and outputs for each workflow.

The biological study was published as:

> Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials. *Current Microbiology, 78*, 1168–1176. https://doi.org/10.1007/s00284-021-02393-0

## 1. Genome sequencing, assembly, and taxonomic identification

### Sequencing and assembly

The JR949 genome was sequenced using the Illumina NextSeq 500 platform. The reads were assembled using SPAdes, producing a draft genome.

| Published assembly feature | Result |
|---|---:|
| Genome length | 6,160,913 bp |
| Contigs | 143 |
| GC content | 46.2% |
| Coding sequences (CDS) | 5,719 |
| Average CDS length | 926.25 bp |
| Pseudogenes | 20 |
| rRNA | 7 |
| tRNA | 37 |
| Miscellaneous RNA | 103 |
| tmRNA | 1 |
| Predicted pathways | 278 |

**Genome accession:** [GCA_013116635.1](https://www.ncbi.nlm.nih.gov/assembly/GCA_013116635.1/)  
**WGS project accession:** [JABFOR000000000](https://www.ncbi.nlm.nih.gov/nuccore/JABFOR000000000)

The repository includes the draft assembly FASTA files, assembly statistics, workflow notes, and a Linux shell script for the SPAdes assembly workflow.

### Species identification

Species-level identification was assessed using ribosomal multilocus sequence typing (rMLST) and digital DNA-DNA hybridization (dDDH).

| Method | Result |
|---|---|
| rMLST | *Paenibacillus alvei* |
| rMLST support | 100% |
| rMLST sequence type | rST 148029 |
| dDDH reference | *P. alvei* DSM 29 |
| GGDC recommended formula | Formula 2 |
| dDDH estimate | **80.80%** |
| 95% confidence interval | 77.8–83.4% |

The dDDH estimate exceeds the conventional 70% species-level threshold and supports the assignment of JR949 to *P. alvei*.

**Computational implementation:** Linux command-line execution of the assembly workflow; a Python command-line client for the PubMLST rMLST REST API; and preservation of the GGDC output and genome-parts verification data. The original article describes rMLST and dDDH as server/tool-based identification methods; the repository additionally includes the Python API workflow and its execution record.

## 2. Genome annotation and functional characterization

### Genome annotation and quality assessment

The genome was annotated using the MicroScope platform. The repository contains the resulting GenBank, GFF, EMBL, nucleotide FASTA, protein FASTA, CDS FASTA, RNA, repeat, and functional annotation exports.

The MicroScope genome record reports a 6,158,034 bp assembly represented by 142 contigs, with 46.18% GC and 5,690 CDS excluding artefacts. Its quality overview reports:

| Quality assessment | Result |
|---|---:|
| CheckM completeness | 99.18% |
| CheckM contamination | 0% |
| CheckM2 completeness | 100% |
| CheckM2 contamination | 0.19% |
| GTDB-Tk classification | *Paenibacillus_B alvei* |

The published assembly statistics and the MicroScope genome-record statistics are retained separately because they differ slightly in assembly length, contig count, and CDS count. They describe distinct records/annotation summaries and should not be merged into a single set of values.

### COG functional classification

COG functional classification was used to characterize the functional distribution of JR949 protein-coding genes.

| Metric | Result |
|---|---:|
| CDS considered in the project summary | 5,690 |
| CDS assigned to at least one COG category | 5,195 |
| Classified fraction | **91.30%** |
| Largest reported category | S: Function unknown |
| Category S assignments | 1,623 (28.52%) |
| Most represented defined category | K: Transcription |
| Category K assignments | 512 (9.00%) |

Other prominent categories included carbohydrate transport and metabolism (G; 434 CDS, 7.63%), amino acid transport and metabolism (E; 427 CDS, 7.50%), and inorganic ion transport and metabolism (P; 295 CDS, 5.18%). The secondary-metabolite biosynthesis, transport, and catabolism category (Q) contained 187 CDS (3.29%).

**Computational implementation:** an eggNOG-mapper command-line workflow is included as a Python script, together with the category summary and visualization. The publication describes MicroScope as the annotation platform and reports COG functional categorization from that analysis; the repository also includes a CLI-oriented eggNOG-mapper workflow for functional annotation and tabulation.

### CAZyme characterization

Carbohydrate-active enzymes were characterized using dbCAN2-derived results. The published study reported **271 carbohydrate-active enzymes** across diverse CAZyme families. Glycosyltransferases (GT; 35.4%) and glycoside hydrolases (GH; 32.1%) were the largest reported subsets.

The CAZyme module contains family-level and carbohydrate-active enzyme gene-cluster summaries, tabular outputs, a distribution figure, and Python utilities for CAZyme/HMMER result processing.

**Computational implementation:** dbCAN2-related annotation outputs and a Python command-line processing workflow, including an HMMER parser. The paper identifies dbCAN2 as the CAZyme annotation resource.

## 3. Whole-genome phylogenetic analysis

A whole-genome phylogenetic comparison was performed using 21 closely related *Paenibacillus* genomes selected on the basis of pairwise genome similarity. The tree was constructed using a neighbor-joining approach.

The phylogenetic analysis placed *P. alvei* JR949 closest to the type strain *P. alvei* DSM 29. The five *P. alvei* strains formed a single clade, with *P. dendritiformis* identified as the closest species outside that group.

The phylogeny directory contains the tree figure exports, original and portable Newick files, pairwise genome-distance data, a distance matrix, and a Python utility for validating/summarizing the supplied tree and distance information.

**Computational implementation:** the published tree-generation workflow used the MicroScope server. Python is used in the portfolio utility for processing and summarizing the tree-associated data; the original MicroScope tree is retained as the source result.

## 4. Comparative pan-genome analysis

The pan-genome analysis compared five *P. alvei* strains:

- JR949
- A6-6i-x
- TS-15
- B-LR1
- DSM 29

Homologous protein-coding genes were grouped into MicroScope gene families (MICFAM) using SiLiX single-linkage clustering. Two identity/coverage parameter configurations are retained in the project materials and are reported separately.

### 50/80 configuration

The 50/80 configuration uses 50% amino-acid identity and 80% alignment coverage. The published study reports:

| Component | MICFAM families | Genes |
|---|---:|---:|
| Pan-genome | 10,263 | 30,572 |
| Core genome | 3,335 | 19,794 |
| Variable genome | 6,928 | 10,778 |

The published analysis identified **769 JR949-specific genes** under this parameter configuration.

### 80/80 configuration

The 80/80 configuration uses 80% amino-acid identity and 80% alignment coverage. The separate tabulated results retained in the repository report:

| Component | MICFAM families | Genes |
|---|---:|---:|
| Pan-genome | 12,495 | 31,194 |
| Core genome | 3,269 | 16,481 |
| Variable genome | 9,226 | 14,713 |

The corresponding strain-level table reports **986 JR949 strain-specific CDS** for this configuration.

The two configurations are kept separate because changing the clustering threshold changes family membership and the resulting pan-, core-, variable-, and strain-specific counts.

**Computational implementation:** comparative gene-family analysis using the MicroScope/MICFAM and SiLiX framework; Python is used to organize the supplied result tables and regenerate summary visualizations. The repository includes family/gene count tables, strain-level partitions, comparative synteny data, and summary plots.

## 5. Biosynthetic gene cluster prediction and characterization

BGC mining was a major component of the study. Five *P. alvei* genomes (JR949, DSM 29, A6-6i-x, TS-15, and B-LR1) were investigated for their secondary-metabolite biosynthetic potential.

The study reported **104 BGCs across the five strains** and **31 BGCs in JR949**. NRPS was the predominant reported biosynthetic class in JR949.

### Reported BGC class distribution in JR949

| Biosynthetic class | Reported proportion |
|---|---:|
| NRPS | 61.5% |
| PKS-NRPS hybrid | 13.4% |
| RiPPs | 7.6% |
| Terpene | 1.9% |
| Type I PKS (PKS I) | 0.9% |
| Other PKS | 0.9% |
| Other | 13.4% |

### Known-cluster matches

The study reported 100% similarity matches for JR949 BGCs associated with:

- Paenibactin
- Paenibacterin
- Anabaenopeptin NZ857
- Icosalide A/B
- Polymyxin
- Bicornutin A1/A2

Additional lower-similarity matches were reported for BGCs related to paenibacterin, polymyxin B, colistin A/B, pellasoren, tridecaptin, pelgipeptin, and marthiapeptide.

### Candidate low-similarity and novel BGCs

The study reported candidate clusters with very low (≤25%) or no similarity to known antiSMASH database entries, including:

- 13 NRPS BGCs
- 3 NRPS-T1PKS hybrid BGCs
- 1 T1PKS BGC
- 1 bacteriocin BGC

Selected ORFs were further investigated using SBSPKS v2, and predicted core structures and IUPAC names were reported for candidate metabolites. The repository includes the five strain-level GenBank inputs, region-wise BGC GenBank files, the JR949 known-BGC and candidate novel-BGC tables, structure images, analysis scripts, and result documentation.

**Computational implementation:** antiSMASH v5.0 command-line workflow for BGC prediction; MIBiG v1.4 cross-referencing for known-cluster comparison; Python scripts for parsing antiSMASH outputs, organizing MIBiG matches, and preparing/summarizing SBSPKS-related sequence/result data. SBSPKS v2 was used for additional NRPS/PKS investigation.

Predicted BGCs and database similarities indicate biosynthetic potential. They do not independently confirm metabolite expression, production, or antimicrobial activity.

## 6. BGC similarity network and class distribution

The antiSMASH-derived BGC GenBank records were analysed using BiG-SCAPE to group related clusters into gene cluster families (GCFs) and construct a BGC similarity network.

The study reported:

| Network result | Count |
|---|---:|
| GCFs across the five strains | 23 |
| Singleton BGCs across the five strains | 45 |
| JR949 BGCs assigned to GCFs | 10 |
| JR949 singleton BGCs | 24 |

The network visualizations represent relationships among BGCs from the five strains, with node colour indicating the source genome and node shape representing biosynthetic class. The repository retains the BiG-SCAPE Docker/command-line working directory, BGC GenBank inputs, genome files, cached analysis data, network figures, and a project-specific launcher.

The distribution of BGC classes among strains was visualized using the **Circlize** package in R. The module contains the R script and the chord diagram, strain-wise BGC distribution plot, and network/family comparison figures.

**Computational implementation:** Docker-based BiG-SCAPE execution through a Linux shell launcher; Python utilities for project organization and result handling; and R/Circlize for chord-diagram visualization. The project also retains CORASON-related launcher/output materials where included in the working directory.

## 7. Computational tools and technical skills represented

The project demonstrates a combination of command-line bioinformatics, workflow scripting, data parsing, comparative genomics, and scientific visualization.

| Area | Tools / methods | Implementation represented in the repository |
|---|---|---|
| Genome assembly | SPAdes | Linux shell scripting and command-line workflow |
| Species identification | PubMLST rMLST | Python CLI/API client using the REST interface |
| Genome relatedness | GGDC / dDDH | Server-generated result interpretation and tabular output handling |
| Genome annotation | MicroScope | GenBank, GFF, EMBL and FASTA annotation exports |
| Functional annotation | eggNOG-mapper / COG | Python command-line workflow and functional-category summaries |
| CAZyme analysis | dbCAN2, HMMER | CAZyme result processing and Python HMMER parser |
| Whole-genome phylogeny | MicroScope, neighbor joining | Newick/tree data handling and Python summary utility |
| Pan-genome analysis | MicroScope MICFAM, SiLiX | Comparative gene-family analysis; Python result summarization and plotting |
| BGC prediction | antiSMASH v5.0 | Linux command-line workflow and GenBank region outputs |
| Known BGC comparison | MIBiG v1.4 / KnownClusterBlast | Reference-match tabulation and Python parsing |
| NRPS/PKS investigation | SBSPKS v2 | ORF-level sequence investigation and result organization |
| BGC similarity network | BiG-SCAPE | Docker-based command-line execution and Linux shell launcher |
| BGC distribution visualization | R / Circlize | R scripting and chord-diagram generation |
| Chemical structure representation | MarvinSketch v20.1 | Predicted core-structure visualization and IUPAC-name presentation |

### Programming and command-line components

**Linux / Bash**
- Shell-based genome assembly workflow.
- Command-line execution wrappers for antiSMASH and Docker-based BiG-SCAPE.
- Directory organization, input/output management, and workflow execution in a Linux environment.

**Python**
- rMLST REST API client and structured result handling.
- eggNOG-mapper/COG workflow script and functional-category processing.
- CAZyme/HMMER parsing utilities.
- antiSMASH region and MIBiG comparison parsers.
- SBSPKS query preparation and result organization.
- Pan-genome and phylogenetic result summarization/visualization utilities.

**R**
- Circlize-based chord diagram representing BGC class distribution across the five strains.

**Docker**
- Containerized BiG-SCAPE execution using the existing project launcher and organized GenBank inputs.

### Bioinformatics data formats handled

The repository includes or processes common bioinformatics formats such as FASTA, GenBank (`.gbk`/`.gb`), GFF, EMBL, TSV, CSV, XLSX, JSON, YAML, and Newick, together with graphical outputs in PNG, JPG, SVG, WEBP, and PDF formats.

## 8. Repository map

| Directory | Main contents |
|---|---|
| `genome_assembly/` | SPAdes assembly workflow, FASTA assemblies, installation/parameter notes, and assembly statistics |
| `genome_identification/` | rMLST identification, Python API workflow, GGDC/dDDH outputs, and species-level interpretation |
| `genome_annotation/` | MicroScope annotation exports, genome feature files, protein/CDS sequences, and functional annotations |
| `COG_analysis/` | COG classification tables, functional summary, visualization, and eggNOG-mapper Python workflow |
| `CAZyme_analysis/` | dbCAN2-derived CAZyme/CGC data, family count tables, distribution figure, and Python scripts |
| `whole_genome_phylogeny/` | Neighbor-joining tree files, pairwise genome distances, Newick files, and Python utility |
| `pan_genome_analysis/` | MICFAM pan/core/variable results, strain-level tables, synteny data, and Python plotting utility |
| `BGC_prediction_analysis/` | Five-strain antiSMASH inputs/regions, known and candidate BGC tables, SBSPKS-related structures, and Python/shell scripts |
| `BGC_similarity_network_and_distribution/` | BiG-SCAPE Docker workflow and outputs, GCF/network figures, Circlize R script, and BGC distribution plots |
| `references/` | Primary publication and software/database references in Markdown and BibTeX formats |

## 9. Overall significance

The combined analyses provide a genome-wide view of JR949, confirm its taxonomic assignment as *P. alvei*, characterize its functional and carbohydrate-active enzyme repertoire, place it in the context of related *Paenibacillus* genomes, and investigate its secondary-metabolite biosynthetic potential.

The BGC analysis is a central outcome of the project. It identified gene clusters with high similarity to several characterized antimicrobial metabolites and a set of candidate NRPS/PKS-rich regions with low or no similarity to known BGCs. Together with the BGC similarity network and comparative analysis of four additional *P. alvei* strains, these results provide a framework for prioritizing candidate biosynthetic pathways for subsequent experimental investigation.

The original study reported antimicrobial activity of JR949 against enteropathogenic *Escherichia coli* (EPEC), *Pseudomonas aeruginosa* PAO1, and methicillin-resistant *Staphylococcus aureus* (MRSA). The genome-mining results identify biosynthetic potential associated with this phenotype; direct confirmation of individual predicted metabolites requires experimental characterization.

## 10. Primary publication

Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials. *Current Microbiology, 78*, 1168–1176.

**DOI:** [https://doi.org/10.1007/s00284-021-02393-0](https://doi.org/10.1007/s00284-021-02393-0)

- Received: 14 October 2020
- Accepted: 7 February 2021
- Published online: 22 February 2021
- Issue date: April 2021

[Download citation (RIS/RefMan)](https://citation-needed.springer.com/v2/references/10.1007/s00284-021-02393-0?format=refman&flavour=citation)
