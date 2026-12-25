# SPAdes Installation and Genome Assembly

## 1. SPAdes installation

SPAdes was installed and used for the de novo assembly of the *Paenibacillus alvei* JR949 genome.

The SPAdes assembler was installed through Bioconda:

```bash
conda create -n spades -c conda-forge -c bioconda spades
conda activate spades
```

The installed SPAdes executable was accessed using `spades.py`.

## 2. Genome assembly

The whole-genome sequencing reads of *P. alvei* JR949, generated using the Illumina NextSeq 500 platform, were assembled using SPAdes.

The assembly was performed using the SPAdes command-line assembler. For paired-end Illumina data, the command is structured as follows:

```bash
spades.py \
    -1 JR949_R1.fastq.gz \
    -2 JR949_R2.fastq.gz \
    -o JR949_spades_assembly
```

The input files represent the forward (R1) and reverse (R2) sequencing reads, and the output directory contains the assembly results.

## 3. SPAdes command-line options

| Option | Description |
|---|---|
| `-1` | Forward paired-end reads (R1) |
| `-2` | Reverse paired-end reads (R2) |
| `-o` | Output directory for the assembly |
| `-t` / `--threads` | Number of CPU threads |
| `-m` / `--memory` | Maximum memory limit in GB |
| `--isolate` | Isolate genome assembly mode |
| `-k` | Specifies the k-mer sizes used during assembly |
| `--careful` | Enables mismatch and short-indel correction |

Thread and memory settings can be supplied when running the assembler. For example:

```bash
spades.py \
    -1 JR949_R1.fastq.gz \
    -2 JR949_R2.fastq.gz \
    -o JR949_spades_assembly \
    -t 8 \
    -m 16
```

## 4. Assembly output

The SPAdes assembly output was generated in the specified output directory. The principal contig assembly file is `contigs.fasta`; the scaffold assembly, when generated, is available as `scaffolds.fasta`.

The draft genome assembly of *P. alvei* JR949 comprised:

| Feature | Result |
|---|---:|
| Number of contigs | 143 |
| Total genome length | 6,160,913 bp |
| Genome size | 6.16 Mb |
| GC content | 46.2% |
| Genome accession | GCA_013116635.1 |
| WGS project accession | JABFOR000000000 |

## 5. References

Bankevich A, Nurk S, Antipov D, et al. (2012). SPAdes: A New Genome Assembly Algorithm and Its Applications to Single-Cell Sequencing. *Journal of Computational Biology*, 19(5), 455–477. https://doi.org/10.1089/cmb.2012.0021

Parameswaran Sree Pranav, et al. (2021). Whole-Genome Sequence Analysis of *Paenibacillus alvei* JR949 Revealed Biosynthetic Gene Clusters Coding for Novel Antimicrobials. *Current Microbiology*, 78, 1168–1176. https://doi.org/10.1007/s00284-021-02393-0
