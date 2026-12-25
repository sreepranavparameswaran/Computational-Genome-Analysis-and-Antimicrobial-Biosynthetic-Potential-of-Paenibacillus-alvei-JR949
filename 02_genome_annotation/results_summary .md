# Genome Annotation Results

## 1. Annotation platform and genome overview

Genome annotation of *Paenibacillus alvei* JR949 was performed using the MicroScope platform (MAGE; Genoscope).

| Parameter | Result |
|---|---|
| Organism | *Paenibacillus alvei* JR949 |
| Gram reaction | Positive |
| NCBI Taxonomy ID | [44250](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=44250) |
| MicroScope assembly ID | `MAGE_000021083.1` |
| NCBI assembly accession | [GCA_013116635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013116635.1) |
| Replicon / WGS record | `JABFOR01.1` |
| Total genome length | 6,158,034 bp |
| GC content | 46.18% |
| Number of contigs | 142 |
| Number of scaffolds | 142 |
| Undetermined bases | 14,100 |
| Total CDS, excluding artefacts | 5,690 |

The MicroScope organism record places the strain within the taxonomy: Bacteria > Bacillati > Bacillota > Bacilli > Caryophanales > Paenibacillaceae > *Paenibacillus* > *Paenibacillus alvei*.

## 2. Genome quality assessment

The MicroScope genome overview reports CheckM and CheckM2 quality assessments.

### CheckM

| Parameter | Result |
|---|---:|
| CheckM version | 1.2.3 |
| Genomes used | 41 |
| Lineage-specific marker set | 523 |
| Assigned lineage | Paenibacillaceae |
| Completeness | 99.1803% |
| Missing markers | 2 |
| Contamination | 0% |
| Duplicated markers | 0 |

### CheckM2

| Parameter | Result |
|---|---:|
| CheckM2 version | 1.1.0 |
| Method | Neural Network (Specific Model) |
| Completeness | 100% |
| Contamination | 0.19% |
| Notes | None |

## 3. GTDB-Tk taxonomic classification

GTDB-Tk (version 2.4.0) classified the genome at the species level using the `ani_screen` assignment method.

**GTDB-Tk taxonomy:**

Bacteria > Bacillota > Bacilli > Paenibacillales > Paenibacillaceae > *Paenibacillus_B* > *Paenibacillus_B alvei*

## 4. Replicon characteristics

The MicroScope replicon record for `WGS JABFOR01.1` contains the following assembly and coding-region statistics.

| Parameter | Result |
|---|---:|
| Sequence length | 6,158,034 bp |
| Undetermined bases | 14,100 |
| GC content | 46.18% |
| Contigs | 142 |
| Scaffolds | 142 |
| CDS | 5,690 |
| Average CDS length | 929.55 bp |
| Average intergenic length | 178.9 bp |
| Protein-coding density | 85.68% |
| Nosferatu repeated regions | 4.15% |
| Pseudogenes | 0 |
| Artefacts | 0 |

The MicroScope status fields `Finished`, `Curated`, `inProgress`, `chkSeq` and `chkStart` were all reported as 0 for this replicon.

## 5. Annotated genomic features

MicroScope reports 5,743 genomic objects in total. Their feature-level breakdown is shown below.

| Feature type | Count |
|---|---:|
| CDS | 5,668 |
| fCDS | 22 |
| tRNA | 37 |
| rRNA | 7 |
| misc_RNA | 8 |
| tmRNA | 1 |
| ncRNA | 0 |
| **Total genomic objects** | **5,743** |

The 5,668 CDS and 22 fCDS features together account for the 5,690 total CDS reported without artefacts in the genome overview.

### Ribosomal RNA

The seven rRNA features comprise:

| rRNA type | Count |
|---|---:|
| 16S rRNA | 1 |
| 23S rRNA | 1 |
| 5S rRNA | 5 |
| **Total** | **7** |

### Transfer RNA

A total of 37 tRNA genes representing 14 different tRNA types were reported.

| tRNA type | Count | tRNA type | Count |
|---|---:|---|---:|
| Ala | 1 | Met | 2 |
| Arg | 4 | Pro | 3 |
| Cys | 1 | Ser | 3 |
| Gln | 1 | Thr | 1 |
| Glu | 2 | Val | 1 |
| Gly | 5 | His | 1 |
| Leu | 7 | Lys | 5 |
| **Total** | **37** | | |

## 6. Annotation records and exports

The MicroScope export interface for the JR949 genome provides genome sequence exports in GenBank, EMBL, GFF3 and FASTA formats. It also provides sequence and annotation-related exports, including CDS, protein, repeat and ncRNA FASTA files, tab-delimited genome and automatic-annotation data, EGGNOG automatic classification, and MicroCyc pathway/genome database data.

The exported files retained in this repository should be listed below once their exact filenames and formats have been confirmed.

## 7. Interpretation

The MicroScope genome overview reports a 6.16 Mb draft assembly comprising 142 contigs, with a GC content of 46.18%. The reported CheckM and CheckM2 results indicate high estimated completeness (99.1803% and 100%, respectively) and low estimated contamination (0% and 0.19%, respectively).

The annotation record contains 5,690 CDS when the 5,668 CDS and 22 fCDS entries are considered together, along with 37 tRNA, 7 rRNA, 8 misc_RNA and 1 tmRNA feature. GTDB-Tk assigned the genome to *Paenibacillus_B alvei* using `ani_screen`.

## 8. Reproducibility and provenance

- **Original annotation platform:** MicroScope (MAGE; Genoscope).
- **Genome record:** `MAGE_000021083.1`, corresponding to NCBI assembly `GCA_013116635.1`.
- **Annotation provenance:** The annotation statistics in this document are transcribed from the MicroScope genome overview supplied for JR949.
- **Command-line execution:** The original annotation was performed through the MicroScope platform. This summary does not represent a local command-line reannotation.
- **Exported data:** Add the actual MicroScope-exported GFF3, GenBank, FASTA and tab-delimited files to the `results/` directory, as available. Do not include a file in the repository tree unless it has actually been downloaded and checked.
