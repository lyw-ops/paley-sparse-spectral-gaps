# Review notes

This is a working paper. AI systems contributed mathematical arguments, preliminary checks, source comparisons and drafting. Human review remains pending. Earlier reviews of research notes do not review the present manuscript.

## Author checks

- Rebuilt the 11-page PDF from a clean build directory, checked final-pass warnings and references, compared the rebuilt bytes and inspected the page renderings.
- Used exact fractions for the product count, parity contradiction and the two real effective support tests. Run `python3 -B checks.py` to repeat the rational comparisons.
- Compared the two inputs and nearby results with the versions listed in [the source notes](PROVENANCE.md).

## Questions for independent review

1. Check the signs on the intersection, treatment of a diagonal zero and Wronskian degree bound in prime characteristic. Check the normalization when summing the column bounds to obtain the fourth trace.
2. Check the nonsquare-coset second moment over complex entries, the three-slot domination before deleting zero products, and the passage from convergence in law to integer coefficient constraints.
3. Check the parity loss for four distinct level indices and the margins at 1.415. The proof gives no numerical spectral gap or explicit prime threshold.
4. In the real effective support proof check the even Chebyshev trace at the endpoints, the order of limits for the blocks, and use of the original weights after clipping.

No build or numerical check establishes general correctness, attribution priority or independent peer review.
