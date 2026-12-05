# Counterexamples to Chervov et al.'s Conjecture 16

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is included in the source. The note is licensed CC BY 4.0.

Run `python3 verify.py` to enumerate the ten words in the length-five example and check its adjacency table. The program checks all ordered-pair distances for two zeros at lengths 5, 8, ..., 29 and for three zeros at lengths 6 and 9. It also checks the two five-cycle floor identities for the first 100 positive parameters and the residue table and pair count for lengths 6 through 257. The general two-zero family and five-cycle residue classification follow from the written proofs.
