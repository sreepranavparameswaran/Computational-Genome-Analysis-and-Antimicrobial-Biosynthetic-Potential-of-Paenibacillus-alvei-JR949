# Biosynthetic gene cluster analysis of *Paenibacillus alvei*

## Scope
Part 1 of the JR949 BGC study: antiSMASH v5.0 command-line prediction of BGCs in five *P. alvei* strains, comparison with characterized clusters in MIBiG v1.4, and downstream ORF-level analysis using SBSPKS v2. This directory does not include the subsequent BiG-SCAPE GCF network, Circlize chord diagram, or MarvinSketch structure workflow. Those are separate downstream analyses. (Part 2)

## Genome inputs
Place the annotated GenBank files in `data/genomes/`:

| Strain | Expected input |
|---|---|
| JR949 | `JR949.gbk` |
| DSM 29 | `DSM29.gbk` |
| A6-6i-x | `A66ix.gbk` |
| TS-15 | `TS15.gbk` |
| B-LR1 | `BLR1.gbk` |

These names follow the files visible in the supplied project screenshot. The runner uses the five filenames listed above; rename the inputs to match, or edit the strain-to-filename mapping in `run_antismash.sh`.

## Workflow
1. `scripts/run_antismash.sh`: runs antiSMASH on each of the five GenBank inputs and stores per-strain results separately.
2. `scripts/parse_antismash_results.py`: parses antiSMASH region GenBank files into a BGC inventory and class distribution.
3. `scripts/mibig_comparison_summary.py`: consolidates MIBiG BGC identifiers and similarity evidence found in KnownClusterBlast output files.
4. `scripts/sbspks_analysis.py extract`: extracts translated CDS/ORF sequences from selected antiSMASH region GenBank files for submission to SBSPKS v2.
5. `scripts/sbspks_analysis.py summarize`: organizes a tabular export downloaded from SBSPKS v2.

## Running
From this directory:

```bash
mkdir -p data/genomes results
# Copy JR949.gbk DSM29.gbk A66ix.gbk TS15.gbk BLR1.gbk into data/genomes/

chmod +x scripts/run_antismash.sh
scripts/run_antismash.sh data/genomes results/antismash 8

python scripts/parse_antismash_results.py \
  --antismash-dir results/antismash --out-dir results

python scripts/mibig_comparison_summary.py \
  --antismash-dir results/antismash \
  --out results/mibig_comparison_summary.csv

python scripts/sbspks_analysis.py extract \
  --antismash-dir results/antismash \
  --out-dir results/sbspks/query_sequences \
  --manifest results/sbspks/query_manifest.csv
```

After querying selected candidate ORFs through the SBSPKS v2 Cluster Search interface, save the tabular export and summarize it:

```bash
python scripts/sbspks_analysis.py summarize \
  --input sbspks_export.tsv \
  --out results/sbspks/sbspks_results_summary.csv
```

## Results and reproducibility
`results_summary.md` records the results stated in the manuscript text supplied for this project. Scripts generate calculated tables from raw antiSMASH/SBSPKS result files when those files are available.

SBSPKS v2 is a web server rather than a standalone CLI application. The helper prepares protein FASTA query files and organizes exported SBSPKS results; it does not claim to execute SBSPKS v2 locally.

## Tools
- antiSMASH 5.0: https://antismash.secondarymetabolites.org/
- antiSMASH command-line documentation: https://docs.antismash.secondarymetabolites.org/
- MIBiG: https://mibig.secondarymetabolites.org/
- SBSPKS v2: http://www.nii.ac.in/sbspks2.html
