#!/usr/bin/env bash

# SPAdes genome assembly workflow
# Organism: Paenibacillus alvei JR949
# Sequencing platform: Illumina NextSeq 500

set -Eeuo pipefail

# 1. Input files and output directory
READS_R1="JR949_R1.fastq.gz"
READS_R2="JR949_R2.fastq.gz"
OUTDIR="JR949_SPAdes_assembly"

# Computational resources
THREADS=8
MEMORY_GB=16

# 2. Activate the SPAdes environment
conda activate spades

# 3. Check input files and SPAdes availability
for READ_FILE in "$READS_R1" "$READS_R2"; do
    if [[ ! -r "$READ_FILE" ]]; then
        echo "ERROR: Cannot access input file: $READ_FILE" >&2
        exit 1
    fi
done

if ! command -v spades.py >/dev/null 2>&1; then
    echo "ERROR: spades.py is not available in the active environment." >&2
    exit 1
fi

echo "SPAdes version:"
spades.py --version

# 4. Perform de novo genome assembly
spades.py \
    -1 "$READS_R1" \
    -2 "$READS_R2" \
    --threads "$THREADS" \
    --memory "$MEMORY_GB" \
    -o "$OUTDIR"

# 5. Identify the assembled genome sequences
CONTIGS="${OUTDIR}/contigs.fasta"
SCAFFOLDS="${OUTDIR}/scaffolds.fasta"

if [[ ! -s "$CONTIGS" ]]; then
    echo "ERROR: SPAdes contig assembly file was not generated." >&2
    exit 1
fi

echo "Genome assembly completed."
echo "Contig assembly: $CONTIGS"

if [[ -s "$SCAFFOLDS" ]]; then
    echo "Scaffold assembly: $SCAFFOLDS"
fi

# 6. Summarize assembly output
echo "Assembly output directory: $OUTDIR"
echo "SPAdes assembly statistics and logs are available in: $OUTDIR"
