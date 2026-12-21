# Sparse spectral gaps for the projective Paley matrix

[Yuwei Lyu](https://github.com/lyw-ops) · Working draft · 22 December 2026

[Read the paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Source comparisons](PROVENANCE.md) · [Review notes](REVIEW.md)

For sufficiently large primes $p$ congruent to 1 modulo 4, let $U$ be the symmetric Paley conference matrix on the projective line divided by $\sqrt p$. Its spectrum is $\{-1,1\}$. The paper gives two conditional bounds away from both endpoints.

| Vectors | Restriction | Inputs from [Kunisky v1](https://hexagonmath.org/pdf/2612.03978v1) |
| --- | --- | --- |
| Complex | At most $1.415\sqrt p$ nonzero coordinates | Theorem 1.3 |
| Real | $\lVert v\rVert_1^2\le 1.209\sqrt p\,\lVert v\rVert_2^2$, any number of coordinates | Theorems 1.3 and 3.1 |

The multipliers are explicit. Gap sizes and prime thresholds are existential. The paper leaves open arbitrary supports up to $2\sqrt p$, a higher sparsity exponent and general diffuse vectors in the localized theta problem. AI systems contributed to the arguments, checks and writing. Human review is pending.

## Reproduce

Use Make, Python 3 with the standard library, and pdfLaTeX with the New PX fonts, amsmath, amsthm, microtype, geometry, fancyhdr, xcolor and hyperref. The author build used pdfTeX 1.40.27 from TeX Live 2025. Run from the repository root.

```sh
make clean
make check
```

This rebuilds into `build/` with fixed timestamps, runs exact comparisons in [checks.py](checks.py), and compares the PDF byte for byte with the saved copy. Font or package revisions may change bytes. Use `make pdf` to replace the saved PDF when intentionally rebuilding. The embedded bibliography needs no network access. No finite search is used to infer either asymptotic claim.

## Terms

The [license](LICENSE) covers the manuscript and LaTeX under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and code under MIT. Credit Yuwei Lyu and link to the [project](https://github.com/lyw-ops/paley-sparse-spectral-gaps).
