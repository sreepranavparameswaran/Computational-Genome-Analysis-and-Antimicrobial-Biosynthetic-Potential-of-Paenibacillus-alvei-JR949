# Methods: BGC prediction and characterization

## Genome set
Five *Paenibacillus alvei* strains were analysed: JR949, DSM 29, A6-6i-x, TS-15 and B-LR1. Annotated genome sequences were provided in GenBank format.

## antiSMASH v5.0 command-line analysis
Biosynthetic gene clusters were predicted using antiSMASH v5.0, run locally through its command-line interface. Each genome was analysed independently, with results written to a strain-specific output directory. Region-level GenBank records and antiSMASH report files were retained for downstream analysis.

Known-cluster comparisons were used to cross-reference predicted regions against characterized BGCs represented in MIBiG. The study specifies MIBiG v1.4. The exact database release installed with the archived antiSMASH environment should be checked against run metadata/database files if the original database bundle is available.

## BGC inventory
The region-level GenBank records are parsed to retrieve strain, record/contig identifier, antiSMASH region number, genomic start and end coordinates, region length, predicted product/class, and the number of CDS features. The class summary retains hybrid-product annotations in the inventory and splits multiple product labels when producing category-level tallies. Because a hybrid region can belong to multiple classes, summed class counts can exceed the number of unique regions.

## MIBiG comparison
KnownClusterBlast outputs are consolidated to identify MIBiG BGC accessions and any reported reference labels or similarity percentages. Each extracted match retains the source filename and nearby source text for traceability. No product name or similarity value is inferred where it is not explicitly present in the antiSMASH output.

## SBSPKS v2
ORFs from selected antiSMASH-predicted NRPS/PKS candidate regions were further queried using SBSPKS v2. The helper script extracts translated CDS sequences from GenBank region records into individual protein FASTA files and records the source strain and region in a manifest. SBSPKS v2 is a web server: the script prepares queries and summarizes downloaded/exported result tables, but does not run SBSPKS v2 as a local command-line program.

## Interpretation
antiSMASH/MIBiG similarity-based product assignments represent computational evidence and do not establish metabolite production experimentally.
