# Methods

## 1. Study design

The study investigated the genome-wide biosynthetic potential of *Paenibacillus alvei* JR949, a soil isolate that exhibited antimicrobial activity against selected bacterial pathogens. Whole-genome sequencing and comparative genomic analysis were used to characterize the strain, define its functional gene content, identify carbohydrate-active enzymes, and investigate its secondary-metabolite biosynthetic gene clusters (BGCs).

The computational analysis combined genome assembly and taxonomic identification with functional annotation, comparative phylogenomics, pan-genome analysis, BGC prediction, and BGC similarity-network construction. Predicted metabolite structures were also examined to characterize candidate products associated with selected BGCs.

## 2. Bacterial strains and growth conditions

*Paenibacillus alvei* JR949 and the indicator organisms used for antimicrobial screening were grown in Luria-Bertani (LB) broth at pH 7.0 and 37 °C. The indicator strains included:

- Enteropathogenic *Escherichia coli* O127:H6 strain E2348/69.
- *Pseudomonas aeruginosa* PAO1.
- Methicillin-resistant *Staphylococcus aureus* N315.

Antibacterial activity was screened using the soft agar overlay method, as described in the study.

## 3. Genomic DNA preparation and 16S rRNA gene analysis

Genomic DNA was extracted from an overnight culture of *P. alvei* JR949 using the QIAGEN DNeasy Blood and Tissue Kit, following the manufacturer's instructions.

The 16S rRNA gene was amplified by PCR using the 27F and 1422R primers. The amplified product was sequenced by Macrogen, Seoul, South Korea. The resulting sequence was compared against reference sequences using NCBI BLAST to establish the initial phylogenetic affiliation of the isolate.

## 4. Whole-genome sequencing and assembly

The whole genome of *P. alvei* JR949 was sequenced using the Illumina NextSeq 500 platform at the SRM-DBT Partnership Centre, SRM University, Chennai, India.

The raw sequencing reads were assembled de novo using SPAdes. The resulting draft genome assembly was used for taxonomic identification, genome annotation, functional analysis, and downstream comparative genomic and biosynthetic gene-cluster analyses.

The genome assembly was deposited in the DDBJ/ENA/GenBank database under whole-genome shotgun accession **JABFOR000000000**. The corresponding assembly accession is **GCA_013116635.1**.

## 5. Genome-based species identification

The taxonomic identity of the isolate was further evaluated using ribosomal multilocus sequence typing (rMLST). The rMLST analysis uses sequence variation across 53 ribosomal protein subunit genes.

Digital DNA-DNA hybridization (dDDH) was performed to confirm the species-level assignment. The dDDH result was compared with the type strain *P. alvei* DSM 29.

## 6. Genome annotation and functional characterization

The draft genome was annotated using the MicroScope integrated annotation platform. The annotation workflow provided coding sequences and functional assignments, including:

- Protein-coding sequences (CDSs).
- Cluster of Orthologous Groups (COG) functional categories.
- Transfer RNA (tRNA).
- Ribosomal RNA (rRNA).
- Miscellaneous RNA (misc_RNA).
- Transfer-messenger RNA (tmRNA).

The annotated genome was also used to summarize the functional composition of the JR949 genome and identify genes associated with secondary-metabolite biosynthesis, transport, and catabolism.

## 7. Carbohydrate-active enzyme analysis

Carbohydrate-active enzymes (CAZymes) were predicted using the dbCAN2 meta server. The analysis classified the identified enzymes into CAZyme families, including glycosyltransferases (GTs) and glycoside hydrolases (GHs), among other enzyme classes.

The resulting annotations were used to describe the carbohydrate-active enzyme repertoire encoded by the JR949 genome.

## 8. Comparative phylogenomic analysis

A whole-genome-based phylogenetic analysis was performed using the MicroScope server. Pairwise genome distances were used to select 21 closely related *Paenibacillus* genomes for phylogenetic tree construction.

The phylogenetic tree was generated using the neighbor-joining algorithm. The resulting topology was used to examine the genome-level relationship of *P. alvei* JR949 with closely related members of the genus *Paenibacillus*, including other *P. alvei* strains.

## 9. Pan-genome analysis of *P. alvei*

The pan-genome analysis included five *P. alvei* strains:

- *P. alvei* JR949.
- *P. alvei* DSM 29.
- *P. alvei* A6-6i-x.
- *P. alvei* TS-15.
- *P. alvei* B-LR1.

The genome sequences of the four reference strains were retrieved from GenBank. The analysis was performed using a minimum amino-acid identity threshold of 50% and an alignment-coverage threshold of 80%.

The resulting gene families were classified into the core genome, variable genome, and strain-specific gene sets. The core genome represented genes shared by all five strains, whereas the variable genome included genes present in a subset of strains, including strain-specific genes.

## 10. Prediction and characterization of biosynthetic gene clusters

Biosynthetic gene clusters associated with secondary-metabolite production were identified using antiSMASH v5.0 and SBSPKS v2.

The predicted BGCs were cross-referenced against the Minimum Information about a Biosynthetic Gene cluster (MIBiG) repository, version 1.4, to identify similarities with characterized biosynthetic pathways and known natural products.

For selected candidate clusters, antiSMASH-generated GenBank records were obtained and processed using BiG-SCAPE. The BGCs were grouped into gene cluster families (GCFs), and sequence-similarity relationships were represented as a network. This enabled comparison of BGC presence, family membership, and biosynthetic-class distribution among the five *P. alvei* genomes.

The open reading frames (ORFs) of candidate BGCs with low or no similarity to known antiSMASH reference clusters were also queried using SBSPKS v2 to identify putative homologous biosynthetic clusters.

## 11. Visualization of BGC distribution and similarity

The distribution of biosynthetic gene-cluster classes among the five *P. alvei* strains was visualized using a chord diagram generated with the Circlize package in R.

The BiG-SCAPE output was visualized as a BGC sequence-similarity network. In this network, node colors represented the source genomes and node shapes represented biosynthetic classes.

These visualizations were used to summarize the distribution of BGC classes, identify BGC families shared among strains, and highlight strain-specific clusters.

## 12. Predicted metabolite structure representation

Candidate core structures associated with selected BGCs were generated using MarvinSketch v20.1. IUPAC names were assigned to the predicted structures where available. The structures and corresponding candidate BGC assignments were used to present the predicted chemical diversity of the JR949 biosynthetic repertoire.

## 13. Software and resources

| Tool or resource | Version reported in the paper | Application |
|---|---:|---|
| Illumina NextSeq 500 | Platform | Whole-genome sequencing |
| SPAdes | Version not specified | De novo genome assembly |
| NCBI BLAST | Version not specified | 16S rRNA sequence comparison |
| rMLST server | Web resource | Ribosomal multilocus sequence typing |
| Digital DNA-DNA hybridization | Web resource/tool | Genome-based species confirmation |
| MicroScope | Platform | Genome annotation, functional annotation, comparative genomic analysis |
| dbCAN2 | Meta server | CAZyme prediction |
| antiSMASH | 5.0 | Biosynthetic gene-cluster prediction |
| SBSPKS | v2 | Analysis of PKS/NRPS biosynthetic systems and candidate homologues |
| MIBiG | 1.4 | Reference database for characterized BGCs |
| BiG-SCAPE | Version not specified | BGC family assignment and similarity-network construction |
| Circlize | R package | Chord-diagram visualization |
| MarvinSketch | 20.1 | Predicted metabolite structures and IUPAC representation |

## 14. Primary publication

Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). Whole-genome sequence analysis of *Paenibacillus alvei* JR949 revealed biosynthetic gene clusters coding for novel antimicrobials. *Current Microbiology*, **78**, 1168–1176. https://doi.org/10.1007/s00284-021-02393-0
