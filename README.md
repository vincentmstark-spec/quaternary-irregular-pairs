# Irregular pairs and a finite-field bound for quaternary codes

**Vincent M. Stark** · [ORCID 0009-0007-8910-7064](https://orcid.org/0009-0007-8910-7064) · December 2026 · Research preprint

[Read the six-page paper](irregular.pdf) · [LaTeX source](irregular.tex) · [Arithmetic checks](rank118.py)

How long must a four-letter tag be to distinguish 60 IDs if three symbols can be wrong and one more is missing at a known location? The proposed answer is exactly **12 positions**. The same answer applies to 58 or 59 IDs. Section 6 gives a construction.

## Why eleven positions fail

Suppose 58 words of length eleven differ in at least eight positions per pair. Call a pair irregular if the words agree in exactly one or two positions. The rank argument in Sections 2–4 forces at least 34 irregular pairs. Sections 4–5 count the same pairs through the symbol frequencies and allow at most 33.

This would improve [Polak’s bound](https://doi.org/10.1007/s10623-017-0366-0) from 60 to 57 for A₄(11,8). Splitting a length-twelve code by one symbol then gives A₄(12,8) ≤ 228. Neither exact maximum is claimed.

## Reproduction

The proof can be read without software. Run the supplementary arithmetic checks with Python 3.10 or newer, standard library only, from this folder.

```sh
python3 -I -B rank118.py
```

The program tests 75,582 multisets of column types and the numerical inequalities. It cannot verify the underlying rank lemma. The final line starts with `PASSED`. To build the manuscript run `tectonic irregular.tex`. With GNU coreutils, use `sha256sum -c SHA256SUMS` to verify the distributed files before rebuilding.

## Contributions

Vincent M. Stark selected the research objective and verification requirements. OpenAI Codex (GPT-6) developed the proof, wrote and ran the calculations and drafted the text. Further AI review was internal. Independent mathematical review and adoption of the proposed bounds in published tables remain open.
