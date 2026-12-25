#!/usr/bin/env python3
"""Submit a bacterial genome assembly to the PubMLST rMLST API."""

import argparse
import base64
import gzip
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

API_URL = (
    "https://rest.pubmlst.org/"
    "db/pubmlst_rmlst_seqdef_kiosk/schemes/1/sequence"
)


def arguments():
    parser = argparse.ArgumentParser(
        description="Identify a bacterial genome using the PubMLST rMLST API."
    )
    parser.add_argument("-i", "--input", required=True, type=Path,
                        help="Genome assembly FASTA file (plain or .gz).")
    parser.add_argument("-o", "--output", type=Path,
                        default=Path("rmlst_results"),
                        help="Output directory (default: rmlst_results).")
    parser.add_argument("--timeout", type=int, default=300,
                        help="API timeout in seconds (default: 300).")
    return parser.parse_args()


def load_fasta(path):
    if not path.is_file():
        raise FileNotFoundError(f"FASTA file not found: {path}")

    opener = gzip.open if path.suffix.lower() == ".gz" else open
    with opener(path, "rb") as handle:
        sequence = handle.read()

    if not sequence.strip():
        raise ValueError("The input FASTA file is empty.")
    if not next((x.strip() for x in sequence.splitlines() if x.strip()), b"").startswith(b">"):
        raise ValueError("The input file does not appear to be FASTA format.")

    return sequence


def query_rmlst(fasta_bytes, timeout):
    payload = {
        "base64": True,
        "details": True,
        "sequence": base64.b64encode(fasta_bytes).decode("ascii"),
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "JR949-rMLST-analysis/1.0",
    }

    try:
        response = requests.post(
            API_URL, json=payload, headers=headers, timeout=timeout
        )
        response.raise_for_status()
        data = response.json()
    except requests.Timeout as exc:
        raise RuntimeError(f"PubMLST request timed out after {timeout} seconds.") from exc
    except requests.HTTPError as exc:
        raise RuntimeError(
            f"PubMLST returned HTTP {response.status_code}: {response.text[:1000]}"
        ) from exc
    except requests.RequestException as exc:
        raise RuntimeError(f"Could not connect to PubMLST: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("PubMLST returned an invalid JSON response.") from exc

    if not isinstance(data, dict):
        raise RuntimeError("Unexpected API response: expected a JSON object.")
    return data


def extract_predictions(data):
    predictions = data.get("taxon_prediction") or []
    if not isinstance(predictions, list):
        raise ValueError("Unexpected taxon_prediction field in API response.")

    results = []
    for item in predictions:
        if isinstance(item, dict):
            results.append({
                "rank": item.get("rank", "Not reported"),
                "taxon": item.get("taxon", "Not reported"),
                "support": item.get("support", "Not reported"),
                "taxonomy": item.get("taxonomy", "Not reported"),
            })
    return results


def save_results(data, predictions, input_path, fasta_bytes, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "rmlst_response.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    timestamp = datetime.now(timezone.utc).isoformat()
    metadata = {
        "analysis": "PubMLST rMLST species identification",
        "input_file": str(input_path.resolve()),
        "input_sha256": hashlib.sha256(fasta_bytes).hexdigest(),
        "input_size_bytes": len(fasta_bytes),
        "api_endpoint": API_URL,
        "run_timestamp_utc": timestamp,
    }
    (output_dir / "run_metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n",
        encoding="utf-8",
    )

    report = [
        "PubMLST rMLST Species Identification",
        "=" * 40,
        f"Input assembly: {input_path.name}",
        f"Run date (UTC): {timestamp}",
        f"Input SHA-256: {metadata['input_sha256']}",
        "",
        "Taxonomic predictions",
        "-" * 40,
    ]

    if predictions:
        for index, result in enumerate(predictions, start=1):
            report.extend([
                f"Prediction {index}",
                f"  Rank: {result['rank']}",
                f"  Taxon: {result['taxon']}",
                f"  Support: {result['support']}%",
                f"  Taxonomy: {result['taxonomy']}",
                "",
            ])
    else:
        report.extend([
            "No taxonomic prediction was returned by the API.",
            "See rmlst_response.json for the complete response.",
            "",
        ])

    report.extend([
        "Output files",
        "-" * 40,
        "rmlst_response.json  Complete API response",
        "run_metadata.json   Input checksum and run metadata",
        "rmlst_summary.txt   Human-readable taxonomic report",
        "",
        f"API endpoint: {API_URL}",
    ])
    (output_dir / "rmlst_summary.txt").write_text(
        "\n".join(report) + "\n", encoding="utf-8"
    )


def main():
    args = arguments()
    try:
        fasta_bytes = load_fasta(args.input)
        print(f"Input assembly: {args.input}")
        print("Submitting assembly to the PubMLST rMLST API...")

        data = query_rmlst(fasta_bytes, args.timeout)
        predictions = extract_predictions(data)
        save_results(data, predictions, args.input, fasta_bytes, args.output)

        if predictions:
            print("\nrMLST identification completed.")
            for result in predictions:
                print(
                    f"{result['rank']}: {result['taxon']} "
                    f"({result['support']}% support)"
                )
        else:
            print("The API returned no taxonomic prediction.")

        print(f"Results saved to: {args.output.resolve()}")
        return 0

    except (OSError, ValueError, RuntimeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
