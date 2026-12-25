# Data notes and consistency checks

1. The supplied figure/table reports 80/80 results: 12,495 pan families, 3,269 core families and 9,226 variable families. It also reports 31,194 pan genes, 16,481 core genes and 14,713 variable genes.
2. The manuscript text separately reports 50/80 results: 10,263 pan families, 3,335 core families and 6,928 variable families; gene totals are 30,572, 19,794 and 10,778 respectively.
3. The per-strain table in the supplied figure reports 986 JR949-specific CDS for the 80/80 result. The prose reports 769 JR949-specific genes for 50/80.
4. The supplied table's core CDS per strain (3,293, 3,290, 3,294, 3,303, 3,301) are not identical to the global core gene total of 16,481. Do not derive one from the other without the original MICFAM membership data.
5. The comparative synteny table is a separate comparative-genomics output and contains 24 replicons. It is retained as a separate dataset rather than treated as the five-genome pan-genome input.
6. No per-gene MICFAM membership file, protein similarity results, or original MicroScope export was supplied. The scripts in this directory summarize supplied values; they do not recreate the original SiLiX clustering.
