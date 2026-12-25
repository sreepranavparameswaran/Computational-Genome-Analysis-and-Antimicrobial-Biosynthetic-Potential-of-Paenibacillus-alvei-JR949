#!/usr/bin/env bash
# Run antiSMASH independently on the five P. alvei genome GenBank files.
# Usage: run_antismash.sh [input_dir] [output_dir] [cpus]
set -Eeuo pipefail

INPUT_DIR="${1:-data/genomes}"
OUTPUT_DIR="${2:-results/antismash}"
CPUS="${3:-8}"
ANTISMASH_BIN="${ANTISMASH_BIN:-antismash}"
ANTISMASH_DB_DIR="${ANTISMASH_DB_DIR:-}"

if ! command -v "$ANTISMASH_BIN" >/dev/null 2>&1; then
    echo "ERROR: antiSMASH executable not found: $ANTISMASH_BIN" >&2
    exit 1
fi
if [[ ! -d "$INPUT_DIR" ]]; then
    echo "ERROR: input directory not found: $INPUT_DIR" >&2
    exit 1
fi

mkdir -p "$OUTPUT_DIR"
HELP_TEXT="$("$ANTISMASH_BIN" --help-showall 2>&1 || "$ANTISMASH_BIN" --help 2>&1 || true)"

# antiSMASH command-line option names differ between releases. Detect the
# option supported by the installed antiSMASH 5 environment.
KNOWN_FLAG=""
if grep -q -- '--cb-knownclusters' <<<"$HELP_TEXT"; then
    KNOWN_FLAG="--cb-knownclusters"
elif grep -q -- '--knownclusterblast' <<<"$HELP_TEXT"; then
    KNOWN_FLAG="--knownclusterblast"
elif grep -q -- '--known-cluster-blast' <<<"$HELP_TEXT"; then
    KNOWN_FLAG="--known-cluster-blast"
else
    echo "ERROR: could not identify a KnownClusterBlast/MIBiG option in antiSMASH help." >&2
    echo "Run '$ANTISMASH_BIN --help-showall' and check the option name for this installation." >&2
    exit 1
fi

# Use only options present in the local executable's help output.
CPU_FLAG="--cpus"
OUT_FLAG="--output-dir"
if ! grep -q -- "$CPU_FLAG" <<<"$HELP_TEXT"; then
    CPU_FLAG="-c"
fi
if ! grep -q -- "$OUT_FLAG" <<<"$HELP_TEXT"; then
    echo "ERROR: --output-dir is not listed by this antiSMASH executable." >&2
    exit 1
fi

declare -A INPUTS=(
    [JR949]="JR949.gbk"
    [DSM29]="DSM29.gbk"
    [A66ix]="A66ix.gbk"
    [TS15]="TS15.gbk"
    [BLR1]="BLR1.gbk"
)

LOG_FILE="$OUTPUT_DIR/antismash_run.log"
{
    echo "Run started: $(date -Is)"
    echo "Executable: $ANTISMASH_BIN"
    echo "Known-cluster option: $KNOWN_FLAG"
    echo "CPUs per genome: $CPUS"
    echo "Input directory: $INPUT_DIR"
    echo "Output directory: $OUTPUT_DIR"
} | tee "$LOG_FILE"

for strain in JR949 DSM29 A66ix TS15 BLR1; do
    input="${INPUTS[$strain]}"
    input_path="$INPUT_DIR/$input"
    strain_out="$OUTPUT_DIR/$strain"

    if [[ ! -s "$input_path" ]]; then
        echo "ERROR: required genome file missing or empty: $input_path" | tee -a "$LOG_FILE" >&2
        exit 1
    fi

    mkdir -p "$strain_out"
    echo "[$(date -Is)] Starting $strain: $input_path" | tee -a "$LOG_FILE"

    cmd=("$ANTISMASH_BIN" --taxon bacteria "$CPU_FLAG" "$CPUS" "$OUT_FLAG" "$strain_out" "$KNOWN_FLAG")
    if [[ -n "$ANTISMASH_DB_DIR" ]]; then
        if grep -q -- '--databases' <<<"$HELP_TEXT"; then
            cmd+=(--databases "$ANTISMASH_DB_DIR")
        else
            echo "ERROR: ANTISMASH_DB_DIR was set but --databases is unsupported by this executable." | tee -a "$LOG_FILE" >&2
            exit 1
        fi
    fi
    cmd+=("$input_path")

    printf 'Command:' | tee -a "$LOG_FILE"
    printf ' %q' "${cmd[@]}" | tee -a "$LOG_FILE"
    printf '\n' | tee -a "$LOG_FILE"

    "${cmd[@]}" 2>&1 | tee -a "$LOG_FILE"
    echo "[$(date -Is)] Completed $strain" | tee -a "$LOG_FILE"
done

echo "All five genome analyses completed: $(date -Is)" | tee -a "$LOG_FILE"
