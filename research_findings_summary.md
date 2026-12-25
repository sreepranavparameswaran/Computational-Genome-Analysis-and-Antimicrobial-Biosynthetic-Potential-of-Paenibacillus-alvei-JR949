# Research Findings Summary

## Study

**Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials**

Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). *Current Microbiology*, 78, 1168–1176.  
https://doi.org/10.1007/s00284-021-02393-0

## 1. Research objective

The study investigated the antimicrobial potential and genomic biosynthetic capacity of *Paenibacillus alvei* JR949, a bacterial isolate obtained from soil collected on the Madurai Kamaraj University campus.

The isolate exhibited antibacterial activity against Enteropathogenic *Escherichia coli* (EPEC), *Pseudomonas aeruginosa* PAO1, and methicillin-resistant *Staphylococcus aureus* (MRSA). Whole-genome sequencing and genome mining were used to characterize the strain, compare it with related *Paenibacillus* genomes, and identify biosynthetic gene clusters potentially responsible for the production of antimicrobial and other specialized metabolites.

The study combined genome characterization, functional annotation, CAZyme prediction, phylogenomic analysis, pan-genome analysis, BGC prediction, and BGC sequence-similarity analysis to examine the biosynthetic diversity of JR949.

## 2. Antibacterial activity and taxonomic identification

The JR949 isolate was obtained from a soil sample collected at the Madurai Kamaraj University campus in Madurai, India.

Antibacterial screening using the soft agar overlay method demonstrated activity against:

- Enteropathogenic *E. coli* O127:H6 strain E2348/69.
- *P. aeruginosa* PAO1.
- MRSA *S. aureus* N315.

The 16S rRNA gene was PCR-amplified and sequenced. Initial BLAST-based analysis identified the isolate as belonging to *Paenibacillus*. Further genome-based identification using rMLST and digital DNA-DNA hybridization confirmed the species assignment as *P. alvei*.

The dDDH value between JR949 and the type strain *P. alvei* DSM 29 (PAV_1c) was **80.80%**, with a reported range of **77.8–83.4%**. This value exceeded the 70% species-level threshold used in the study.

## 3. Genome sequencing and assembly

The whole genome was sequenced using the Illumina NextSeq 500 platform. The raw reads were assembled using SPAdes.

The draft genome of *P. alvei* JR949 comprised:

| Genome feature | Result |
|---|---:|
| Total genome length | 6,160,913 bp |
| Genome size | 6.16 Mb |
| GC content | 46.2% |
| Number of contigs | 143 |
| Protein-coding sequences (CDSs) | 5,719 |
| Average CDS length | 926.25 bp |
| Pseudogenes | 20 |
| rRNA genes | 7 |
| tRNA genes | 37 |
| misc_RNA genes | 103 |
| tmRNA genes | 1 |
| Predicted pathways | 278 |

The whole-genome shotgun project was deposited under accession **JABFOR000000000**. The genome assembly accession is **GCA_013116635.1**.

## 4. Genome annotation and COG functional characterization

The draft genome was annotated using the MicroScope integrated annotation platform. The predicted protein-coding genes were functionally classified into 24 COG categories.

Among the 5,719 coding sequences:

| Functional annotation result | Number of CDSs | Percentage |
|---|---:|---:|
| Secondary-metabolite biosynthesis, transport, and catabolism | 196 | 3.4% |
| General function prediction only | 751 | 13.1% |
| Function unknown | 359 | 6.2% |

The COG analysis provided an overview of the functional composition of the JR949 genome and highlighted the representation of genes associated with secondary-metabolite biosynthesis, transport, and catabolism.

## 5. Carbohydrate-active enzyme repertoire

The CAZyme analysis using dbCAN2 identified **271 carbohydrate-active enzymes** in the JR949 genome.

The largest enzyme groups were:

- **Glycosyltransferases (GT): 35.4%.**
- **Glycoside hydrolases (GH): 32.1%.**

These groups represented the major components of the predicted carbohydrate-active enzyme repertoire, indicating a diverse set of enzymes involved in carbohydrate-related biosynthetic and degradative processes.

## 6. Comparative phylogenomic analysis

A whole-genome-based phylogenetic tree was constructed using 21 closely related *Paenibacillus* genomes selected on the basis of pairwise genome distances.

The analysis placed *P. alvei* JR949 close to the *P. alvei* type strain DSM 29, followed by strains A6-6i-x, TS-15, and B-LR1. All five *P. alvei* strains clustered together in a single clade. *Paenibacillus dendritiformis* was identified as the closest species outside this *P. alvei* cluster in the reported tree.

The genome-based phylogeny supported the taxonomic placement of JR949 and provided the comparative framework for the subsequent five-strain pan-genome and BGC analyses.

## 7. Pan-genome analysis of five *P. alvei* strains

The pan-genome analysis compared five *P. alvei* genomes: JR949, DSM 29, A6-6i-x, TS-15, and B-LR1. Homology assignment used a minimum of 50% amino-acid identity and 80% alignment coverage.

The combined analysis included 30,572 coding genes and identified a pan-genome of **10,263 gene families**.

| Pan-genome component | Number of genes |
|---|---:|
| Pan-genome | 10,263 |
| Core genome | 3,335 |
| Variable genome | 6,928 |
| JR949-specific genes | 769 |

The core genome represented the genes shared among all five strains, while the variable genome comprised genes present in only a subset of the strains, including strain-specific genes.

The identification of 769 genes unique to JR949 revealed a distinct component of its genomic repertoire relative to the four other *P. alvei* strains.

## 8. Biosynthetic gene-cluster prediction

Genome mining using antiSMASH identified a substantial repertoire of secondary-metabolite biosynthetic gene clusters. The study reports **31 BGCs in the JR949 genome** in its abstract. Across the five *P. alvei* genomes examined, **104 BGCs** were predicted.

The NRPS superfamily was the predominant BGC class in JR949. The reported distribution of BGC classes in this strain was:

| Biosynthetic class | Proportion |
|---|---:|
| Non-ribosomal peptide synthetase (NRPS) | 61.5% |
| PKS-NRPS hybrid | 13.4% |
| Ribosomally synthesized and post-translationally modified peptides (RiPPs) | 7.6% |
| Terpene | 1.9% |
| Type I polyketide synthase (T1PKS) | 0.9% |
| Other polyketide synthases (PKSother) | 0.9% |
| Other BGC types | 13.4% |

The high proportion of NRPS clusters highlights the strong representation of non-ribosomal peptide biosynthetic potential in JR949.

## 9. BGC distribution and gene-cluster families among five strains

BiG-SCAPE was used to group predicted BGCs into gene cluster families and construct a sequence-similarity network for the five *P. alvei* genomes.

The comparative analysis identified 23 gene cluster families across the five strains and 45 singleton BGCs. JR949 was represented by 24 of the 45 singleton clusters.

Several BGCs were shared among multiple *P. alvei* strains:

- **Paenibactin, fusaricidin, and paenibacterin** BGCs were detected in all five strains.
- A bacteriocin cluster and a hybrid cluster containing sactipeptide and resorcinol features, without similarity to known compounds, were shared among all five strains.
- The **pellasoren** BGC was found in JR949, B-LR1, and DSM 29.
- **Anabaenopeptin** was detected in JR949 and DSM 29.
- A putative BGC showing 7% similarity to chejuenolide A/B, with characteristic ORF similarities to lichenycin-, anabaenopeptin-, aeruginosin-, and fusaricidin-associated sequences, was also identified in JR949 and DSM 29.
- A PKS-NRPS hybrid cluster was shared by JR949, TS-15, and A6-6i-x.
- An NRPS BGC with no similarity to known antiSMASH database entries was identified in JR949 and A6-6i-x.

The BGC network and comparative distribution analysis revealed both conserved biosynthetic families and clusters with a more restricted distribution among the five strains.

## 10. BGCs with similarity to characterized metabolites

The antiSMASH results were cross-referenced against the MIBiG repository. Six JR949 BGC regions showed 100% similarity to known biosynthetic gene clusters:

| Region | Predicted product | Biosynthetic class | MIBiG accession |
|---|---|---|---|
| 10.1 | Paenibactin | NRPS | BGC0000401 |
| 32.1 | Paenibacterin | NRPS | BGC0000400 |
| 36.1 | Anabaenopeptin NZ857 | NRPS | BGC0001479 |
| 53.1 | Icosalide A/B | NRPS | BGC0001833 |
| 60.1 | Bicornutin A1/A2 | NRPS | BGC0001135 |
| 77.1 | Polymyxin | NRPS | BGC0000408 |

Additional BGCs showed lower sequence similarities to characterized biosynthetic clusters:

| Predicted reference product(s) | Reported similarity |
|---|---:|
| Paenibacterin, polymyxin B, and colistin A/B | 60% |
| Pellasoren | 41% |
| Tridecaptin | 40% |
| Pelgipeptin | 37% |
| Marthiapeptide A | 33% |

These results indicate that JR949 contains BGCs related to several previously characterized antimicrobial peptide and lipopeptide families.

## 11. Candidate novel biosynthetic gene clusters

The study identified additional BGCs with very low similarity (≤25%) or no similarity to known clusters in the antiSMASH reference database.

The reported candidate groups included:

- 13 putative NRPS BGCs.
- 3 NRPS-T1PKS hybrid clusters.
- 1 T1PKS BGC.
- 1 bacteriocin BGC.

The ORFs of these candidate clusters were queried using SBSPKS v2 to identify putative homologous biosynthetic systems. The antiSMASH predictions were also used to derive candidate core structures and generate corresponding IUPAC names where possible.

Several candidates showed only weak similarity to characterized products. Examples reported in the candidate-BGC table include a region with 25% similarity to fusaricidin, a hybrid cluster with 25% similarity to pellasoren, and a T1PKS region with 7% similarity to chejuenolide A/B. Other candidate regions did not show a matching known product in the database.

The predicted structures were represented using MarvinSketch and are presented in the paper's Figure 5.

## 12. Integrated interpretation

The study combined observed antibacterial activity with genome-based characterization of the biosynthetic repertoire of *P. alvei* JR949. The genome contained a broad set of genes associated with cellular metabolism, carbohydrate-active enzymes, and specialized metabolite biosynthesis.

The comparative genomic analysis placed JR949 among closely related *P. alvei* strains and identified both conserved and strain-specific gene content. Its 769 strain-specific genes and the distribution of BGC families among the five compared genomes highlighted the distinctive genomic composition of JR949.

The BGC analysis revealed clusters associated with known antimicrobial metabolites, including paenibactin, paenibacterin, anabaenopeptin, icosalide, bicornutin, and polymyxin. Additional clusters showed partial similarity to other antimicrobial compounds, while multiple candidate NRPS, NRPS-T1PKS hybrid, T1PKS, and bacteriocin clusters had low or no similarity to known reference clusters.

Together, these findings establish *P. alvei* JR949 as a strain with experimentally observed antibacterial activity and a broad predicted secondary-metabolite biosynthetic repertoire. The genome-mining results provide a set of candidate BGCs and predicted metabolites for further chemical and functional characterization.

## 13. Primary publication

Pranav, P. S., Mahalakshmi, B., Sivakumar, R., Karthikeyan, R., & Rajendhran, J. (2021). Whole-genome sequence analysis of *Paenibacillus alvei* JR949 revealed biosynthetic gene clusters coding for novel antimicrobials. *Current Microbiology*, 78, 1168–1176. https://doi.org/10.1007/s00284-021-02393-0
