#!/usr/bin/env bash

set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BIGSCAPE_DIR="${SCRIPT_DIR}/bigscape"
LAUNCHER="${BIGSCAPE_DIR}/run_bigscape"
RESULTS_DIR="${BIGSCAPE_DIR}/results"
INPUT_DIR="${RESULTS_DIR}/gbks"
OUTPUT_DIR="${RESULTS_DIR}/output"

die() {
    printf 'ERROR: %s\n' "$*" >&2
    exit 1
}

[[ -d "${BIGSCAPE_DIR}" ]] || die "BiG-SCAPE directory not found: ${BIGSCAPE_DIR}"
[[ -f "${LAUNCHER}" ]] || die "Expected BiG-SCAPE launcher not found: ${LAUNCHER}"
[[ -d "${INPUT_DIR}" ]] || die "BGC GenBank input directory not found: ${INPUT_DIR}"

# Count GenBank files accepted by the input preparation used for this project.
shopt -s nullglob
gbk_files=( "${INPUT_DIR}"/*.gbk "${INPUT_DIR}"/*.gb "${INPUT_DIR}"/*.gbff )
shopt -u nullglob

(( ${#gbk_files[@]} > 0 )) || die "No .gbk, .gb, or .gbff files found in ${INPUT_DIR}"

mkdir -p "${OUTPUT_DIR}"

if [[ ! -x "${LAUNCHER}" ]]; then
    die "The existing launcher is not executable. Run: chmod +x \"${LAUNCHER}\""
fi

printf '%s\n' "BiG-SCAPE analysis: Paenibacillus alvei five-strain BGC dataset"
printf 'Launcher:       %s\n' "${LAUNCHER}"
printf 'Input GenBanks: %s\n' "${INPUT_DIR}"
printf 'Output folder:  %s\n' "${OUTPUT_DIR}"
printf 'GenBank files:  %s\n' "${#gbk_files[@]}"
printf '\n'

# This follows the BiG-SCAPE v1 launcher syntax used in the project tutorial:
# run_bigscape <input_genbank_directory> <output_directory>
cd "${BIGSCAPE_DIR}"
"${LAUNCHER}" "${INPUT_DIR}" "${OUTPUT_DIR}"

printf '\nBiG-SCAPE command completed.\n'
printf 'Inspect the generated results under: %s\n' "${OUTPUT_DIR}"
