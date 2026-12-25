# Digital DNA-DNA Hybridization (dDDH)

## Overview

Digital DNA-DNA hybridization (dDDH) was used to assess the genomic relatedness of *Paenibacillus alvei* JR949 to the reference strain *Paenibacillus alvei* DSM 29. The comparison was performed using the Genome-to-Genome Distance Calculator (GGDC).

**Analysis platform:** [Genome-to-Genome Distance Calculator (GGDC)](https://ggdc.dsmz.de/)  
**Program:** GBDP2_BLASTPLUS  
**Submission ID:** `20-06-19-22-52-4388560`

## Genome comparison

| Parameter | Value |
|---|---|
| Query genome | `JABFOR000000000` (*P. alvei* JR949) |
| Reference genome | `NZ_AMBZ01000001–NZ_AMBZ01000021` (*P. alvei* DSM 29) |
| Recommended formula | Formula 2: identities / HSP length |
| Distance (Formula 2) | 0.0225 |
| dDDH estimate (Formula 2) | **80.80%** |
| 95% confidence interval | 77.8–83.4% |
| Probability of DDH >70% | 91.15% |
| Probability of DDH >79% | 49.18% |
| Difference in G+C content | 0.01 percentage points |

## Result and interpretation

GGDC identified Formula 2 (identities / HSP length) as the recommended formula. Its estimated dDDH value was **80.80%**, with a model-based 95% confidence interval of **77.8–83.4%**.

The estimate is above the conventional 70% dDDH species-level threshold and therefore supports the assignment of JR949 to *Paenibacillus alvei*. The reported probability that DDH exceeds 70% was 91.15%.

The probability that DDH exceeds 79% was 49.18%. This value is retained as reported by GGDC and is not interpreted here as strong evidence for a subspecies-level assignment.

The other two formulas returned estimates of 82.00% (Formula 1) and 84.70% (Formula 3). All three outputs are preserved in `results/ggdc_results.txt`; Formula 2 is emphasized because GGDC labels it as recommended.

## Genome-parts verification

The GGDC genome-parts file is retained as `results/genome_parts.yaml`. It lists the sequence parts used for the query and reference genomes and reports their aggregate lengths and G+C contents.

According to this file:

- Query genome: 142 sequence parts, 6,143,934 bp, 46.1847% G+C.
- Reference genome: 21 sequence parts, 6,553,720 bp, 46.1734% G+C.

The file is retained as the original verification record. These aggregate values describe the genome parts submitted for this GGDC run.

## Files

```text
02_dDDH/
├── README.md
└── results/
    ├── ggdc_results.txt
    └── genome_parts.yaml
```

- `ggdc_results.txt`: complete GGDC result text, including all three formula outputs and the explanatory text supplied with the result.
- `genome_parts.yaml`: GGDC genome-parts verification file uploaded with the analysis.

## Reproducibility note

This dDDH analysis was performed through the GGDC web server. The original server output and genome-parts verification file are retained here. No command-line execution script is provided because this analysis was not run locally through a CLI workflow.
