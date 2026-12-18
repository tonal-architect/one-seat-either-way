# One seat either way: rounding and its limits in matching with couples

Paper and programs (Michael Bushko, 2026), https://doi.org/10.5281/zenodo.25320509, version 1.1 (all-versions DOI). Project repository at https://github.com/tonal-architect/one-seat-either-way.

When couples look for jobs together, a stable matching of doctors to hospitals may not exist. One always exists if each hospital may change its number of positions by at most two (Nguyen and Vohra 2018). Is one enough? The paper shows how far the usual method, rounding a fractional solution, can go: it proves the answer yes for at most 7 hospitals, and for at most 12 if no couple applies to the same hospital twice, and exhibits a 43-hospital market in which support-preserving rounding fails despite a stable assignment at the original capacities. The general question remains open.

## What is whose

- The question is due to T. Nguyen and R. Vohra (2018), the conjecture to Z. Wu, G. Xu and P. Biro (arXiv:2610.32793).
- T. Atashbar (doi:10.5281/zenodo.25105016) first proved the case of at most 4 hospitals, with the same rounding idea.
- The balancing theorem behind Theorem 9 is due to Bansal, Dadush, Garg and Lovett, and Harshaw, Savje, Spielman and Zhang.

## Contents

| Folder | What it is |
|---|---|
| `paper/` | `paper.pdf` and its LaTeX source |
| `code/` | the programs named in the paper |

## Run the programs

Python 3. The last two need `numpy` and `scipy`. Run inside `code/`:

| Command | What it checks | Arithmetic |
|---|---|---|
| `python check_bounds.py` | the two tables for at most 12 hospitals | exact |
| `python check_example.py` | the market with 43 hospitals and its stable matching | exact |
| `python check_small.py` | the example with four agents; the lemma on sizes 3 and 4, on a grid | exact |
| python check_rational.py | independent vertex and probability bounds | exact |
| `python check_unique.py` | the market with 43 hospitals has only one certified fractional solution | floating point |
| `python lottery_test.py 5000` | the random test of the conjecture (about 10 minutes); output in `lottery_test_output.txt` | floating point |

## Changes in 1.1

The abstract states the certificate restriction on uniqueness. The paper clarifies stability, flow, covariance and the two solver stages. The underlying results and sample counts are unchanged. The new rational check uses only the standard library. Use Python 3.12 without optimization. The lottery run used NumPy 2.5.5 and SciPy 1.18.1. Initial status 2 means the first program reported infeasibility. The second program records empty sets, solver errors and discrepancies over 1e-6 separately. The sample is conditioned on a feasible initial solve and nontrivial support above 1e-9.

## Status and use of AI

The proofs, the programs and the text were written with AI systems (Claude, Anthropic, and ChatGPT, OpenAI) working under the author's direction. Both systems checked the arguments with their own programs. OpenAI Codex (GPT-6) checked the arguments, added independent rational calculations, separated solver outcomes in the lottery experiment and revised the text. The author has read the paper but has not checked the proofs in detail, and it has not yet been reviewed by an outside mathematician. The author takes full responsibility for the content.

## Licenses

Programs: MIT License (`LICENSE`). Paper and text: CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).
