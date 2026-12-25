# SPAdes Genome Assembly of *Paenibacillus alvei* JR949

## Overview

The whole-genome sequence of *Paenibacillus alvei* strain JR949 was generated using the Illumina NextSeq 500 platform at the SRM-DBT Partnership Centre, SRM University, Chennai, India. The raw sequencing reads were assembled using **SPAdes**.

The resulting draft genome assembly comprises **143 contigs**, with a total genome length of **6,160,913 bp (approximately 6.16 Mb)** and an average GC content of **46.2%**.

## Genome Assembly Information

| Parameter | Result |
|---|---:|
| Organism | *Paenibacillus alvei* JR949 |
| Sequencing platform | Illumina NextSeq 500 |
| Sequencing facility | SRM-DBT Partnership Centre, SRM University, Chennai, India |
| Assembly software | SPAdes |
| Assembly accession | `GCA_013116635.1` |
| Total genome length | 6,160,913 bp |
| Genome size | 6.16 Mb |
| Number of contigs | 143 |
| GC content | 46.2% |

## Assembly Summary

The Illumina whole-genome sequencing reads were assembled using SPAdes to generate the draft genome sequence of *P. alvei* JR949. The resulting assembly was used for subsequent genome annotation, comparative genomic analysis, and biosynthetic gene cluster identification.

The assembled genome is available in the NCBI Assembly database under accession **`GCA_013116635.1`**.

## Workflow

The genome assembly workflow consists of the following main steps:

1. Whole-genome sequencing of *P. alvei* JR949 using the Illumina NextSeq 500 platform.
2. Assembly of the sequencing reads using SPAdes.
3. Generation of the draft genome assembly in FASTA format.
4. Use of the assembled genome for downstream annotation and genomic analyses.

## Files in This Directory

| File | Description |
|---|---|
| `README.md` | Overview and reported assembly information |
| `installation.md` | SPAdes installation instructions |
| `assembly_workflow.sh` | SPAdes assembly workflow script |
| `parameters.md` | Description of SPAdes command-line parameters |
| `references.md` | Software and research references |

## Citation

The assembly information is reported in:

Parameswaran Sree Pranav, Balasubramanian Mahalakshmi, Ramamoorthy Sivakumar, Raman Karthikeyan, and Jeyaprakash Rajendhran. (2021). **Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials.** *Current Microbiology*, 78, 1168–1176.

https://doi.org/10.1007/s00284-021-02393-0

SPAdes:

Bankevich A, Nurk S, Antipov D, Gurevich AA, Dvorkin M, et al. (2012). SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing. *Journal of Computational Biology*, 19, 455–477.

https://doi.org/10.1089/cmb.2012.0021
