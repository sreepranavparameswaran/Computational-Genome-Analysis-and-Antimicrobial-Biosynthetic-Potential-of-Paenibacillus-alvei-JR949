# BiG-SCAPE similarity network analysis

This directory contains the project-specific launcher for the BiG-SCAPE analysis of biosynthetic gene clusters from five *Paenibacillus alvei* strains:

- JR949
- DSM 29
- A6-6i-x
- TS-15
- B-LR1

## Expected directory structure

```text
BGC_similarity_network_and_distribution/
├── run_bigscape_jr949.sh
└── bigscape/
    ├── run_bigscape
    ├── run_corason
    └── results/
        ├── gbks/
        ├── genomes/
        ├── output/
        └── data_bigscape_corason.sh
```

The `gbks/` directory contains the antiSMASH GenBank files for the predicted BGC regions. The `genomes/` directory retains the genome files associated with the analysis. BiG-SCAPE output is written to `results/output/`.

## Run

From this directory:

```bash
chmod +x run_bigscape_jr949.sh
bash run_bigscape_jr949.sh
```

The script calls the existing `bigscape/run_bigscape` launcher with the project-specific input and output directories:

```bash
./run_bigscape results/gbks results/output
```

The launcher is retained as supplied in the original BiG-SCAPE working directory. This project wrapper does not replace or modify the Docker configuration embedded in that launcher.

## Results

After a successful run, inspect the generated BiG-SCAPE output under `bigscape/results/output/`. For BiG-SCAPE versions that generate the interactive results page, open the resulting `index.html` in a web browser. Network files can also be imported into Cytoscape for further inspection.

## Scope

This workflow covers the BGC similarity-network/GCF analysis using BiG-SCAPE. The downstream Circos/Circlize chord-diagram visualization is a separate analysis step and is not performed by this launcher. CORASON is also not invoked by this script.
