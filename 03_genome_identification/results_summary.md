# Genome Identification Results

## Overview

The draft genome of *Paenibacillus alvei* JR949 was assessed using two complementary genome-based identification methods: ribosomal multilocus sequence typing (rMLST) and digital DNA-DNA hybridization (dDDH). Both analyses supported the identification of the isolate as *Paenibacillus alvei*.

## 1. rMLST identification

**Platform:** PubMLST rMLST REST API  
**Implementation:** Python script (`rmlst_identification.py`)  
**Input assembly:** `JABFOR01.1-Contigs.fasta`  

The genome assembly was submitted to the PubMLST rMLST REST API using a Python implementation. The API returned a species-level taxonomic prediction of *Paenibacillus alvei* with **100% support**.

| Parameter | Result |
|---|---|
| Taxonomic rank | Species |
| Identification | *Paenibacillus alvei* |
| Support | **100%** |
| rMLST sequence type (rST) | 148029 |
| API | PubMLST rMLST REST API |

The result provides a species-level identification based on the rMLST marker set. The complete API response, human-readable summary, input metadata and execution record are retained in `01_rMLST/`.

## 2. Digital DNA-DNA hybridization (dDDH)

**Platform:** [Genome-to-Genome Distance Calculator (GGDC)](https://ggdc.dsmz.de/)  
**Program:** GBDP2_BLASTPLUS  
**Submission ID:** `20-06-19-22-52-4388560`

The dDDH comparison was performed between the JR949 query genome and the reference genome of *Paenibacillus alvei* DSM 29.

| Parameter | Result |
|---|---|
| Query genome | `JABFOR000000000` |
| Reference genome | `NZ_AMBZ01000001–NZ_AMBZ01000021` |
| Reference strain | *Paenibacillus alvei* DSM 29 |
| Recommended formula | Formula 2: identities / HSP length |
| Distance | 0.0225 |
| dDDH estimate | **80.80%** |
| Model-based 95% confidence interval | 77.8–83.4% |
| Probability of DDH >70% | 91.15% |
| Probability of DDH >79% | 49.18% |
| G+C difference | 0.01 percentage points |

GGDC designated Formula 2 as the recommended formula. The resulting dDDH estimate of **80.80%** exceeds the conventional 70% species-level threshold and supports the assignment of JR949 to *P. alvei*. The probability of DDH exceeding 70% was 91.15%.

The other formulas returned estimates of 82.00% (Formula 1) and 84.70% (Formula 3). These values are retained in the complete GGDC output. Formula 2 is used as the principal result because it is explicitly identified as recommended by GGDC.

The accompanying genome-parts verification file records 142 query sequence parts totalling 6,143,934 bp and 21 reference sequence parts totalling 6,553,720 bp. The detailed verification record is retained in `02_dDDH/results/genome_parts.yaml`.

## 3. Combined interpretation

The two methods independently support the identification of the JR949 genome as *Paenibacillus alvei*:

- **rMLST:** species-level prediction of *P. alvei* with 100% support (rST 148029).
- **dDDH:** 80.80% using the GGDC-recommended Formula 2, above the conventional 70% species-level threshold, in comparison with *P. alvei* DSM 29.

Together, these results provide complementary support for the species identification of strain JR949.

## 4. Analysis records

```text
genome_identification/
├── README.md
├── results_summary.md
├── 01_rMLST/
│   ├── rmlst_identification.py
│   ├── rmlst_execution_log.md
│   └── results/
│       ├── rmlst_response.json
│       ├── rmlst_summary.txt
│       └── run_metadata.json
└── 02_dDDH/
    ├── README.md
    └── results/
        ├── ggdc_results.txt
        ├── ggdc_results.csv
        └── genome_parts.yaml
```

### Reproducibility notes

- The rMLST analysis is documented as a local Python command-line execution that submitted the assembly to the PubMLST REST API. The script, complete API response, summary and run metadata are retained in `01_rMLST/`.
- The dDDH analysis was performed using the GGDC web server. Its original results and genome-parts verification record are retained in `02_dDDH/`. No local command-line execution script is associated with this analysis.
