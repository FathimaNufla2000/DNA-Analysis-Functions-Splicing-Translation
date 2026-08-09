# DNA Analysis Functions: Validation, Hamming Distance, Splicing & Translation

A Python script written for a Bioinformatics practical. It defines reusable functions for basic DNA sequence analysis (validity check, Hamming distance, transition/transversion classification), then runs a full pipeline on a longer DNA sequence: complementary strand generation, transcription to RNA, intron splicing, and translation to protein.

## Features

### Part 1 — Core DNA Functions
- **`is_valid_dna(sequence)`** — checks that a sequence only contains valid DNA bases (A, T, G, C).
- **`hamming_distance(seq1, seq2)`** — counts the number of mismatched positions between two equal-length sequences.
- **`mutation_type(seq1, seq2, position)`** — classifies the mutation at a given position as a **Transition** (purine↔purine or pyrimidine↔pyrimidine) or **Transversion** (purine↔pyrimidine), or reports "No mutation".

### Part 2 — DNA Processing Pipeline
1. Converts a raw (lowercase, multi-line) DNA sequence to uppercase.
2. Generates the **complementary DNA strand** (A↔G, T↔C substitution as defined in this script).
3. **Transcribes** the complementary strand into RNA (T → U).
4. **Splices** the RNA by removing a defined intron region and joining the two exons.
5. **Translates** the spliced RNA into a protein sequence using a codon table, stopping at the first stop codon.

## Requirements

- Python 3.x (no external libraries needed)

## How to Run

```bash
python3 dna_functions_and_splicing.py
```

## Sample Output

**Part 1:**
```
True
7
Transition
```

**Part 2 (truncated RNA/complementary strand output for brevity):**
```
Complimentary DNA:  CCCACCCCGACUCCAUUACGGUGUCGACGACAGUGAAUCAGGUGGUGGGCUCAGCGA ...
RNA :  CCCACCCCGACUCCAUUACGGUGUCGACGACAGUGAAUCAGGUGGUGGGCUCAGCGA ...
The splicing DNA is : CCCACCCCGACUCCAUUACGGUGUCGACGACAGUGAAUCAGGUGGUGGGCUCAGCGACCAAUAUGCCAAGGGCUCAGUGGCGCCUUAAAUUGCACCA ...
Protein seq:  PPHIPPPRDILSPHILYMRGVCVSRDMRDIQSV
```

## Concepts Covered

- DNA sequence validation
- Point mutations & Hamming distance
- Transition vs transversion classification
- DNA base substitution / complementary strand generation
- Transcription (DNA → RNA)
- RNA splicing (exon–intron structure, intron removal)
- Translation (RNA → protein) using the standard genetic code

## Author

Fathima Nufla — Bioinformatics Practical