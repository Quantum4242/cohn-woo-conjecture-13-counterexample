# Cohn–Woo Conjecture 13 — archived research record

<PRIVATE_PERSON>

**Status: ARCHIVED (3 December 2026).** No further attack or submission is planned from this project. The repository preserves the calculations and certificates honestly, without a first-discovery claim.

## Why the project is archived

The target was Cohn–Woo (2012), Conjecture 13: for every completely monotonic potential on (0,4], either the Petersen code or the orthogonal-pentagon code minimizes energy among ten-point configurations on S³, with the three-point bound always sharp for the minimizing code.

The 2026 paper by Kryvonos, Liehr, and Taylor, *Energy minimization for eight points on the sphere* (arXiv:2609.22077), studies the neighboring but distinct Cohn–Woo Conjecture 14: eight points on S² and the square-antiprism family. Its Theorem 1.3 and Section 8 give several counterexamples to that universality conjecture. Section 1.4 explicitly credits GPT-6 Astra with the main proof ideas of Theorems 1.1–1.3 and describes the authors' work digesting the proof, simplifying numerical certificates, Lean-verifying them, and extending the all-Riesz-exponent result. Sections 2–6 and 9 document the three-point SDP, Hermite minorants, exact/interval certificates, equality recovery, and Lean verification.

This is substantial prior art for the broader research pattern used here: counterexamples to universal optimality, completely monotonic potentials, deformation/energy comparisons, three-point bounds, computer-assisted certificates, and formal verification. Cohn–Woo §5.3 also explicitly reduces Conjecture 13 to mixed polynomial potentials of the form (4-r)^j + α(4-r)^k with 3≤j≤6 and k≥7; our selected (j,k)=(3,17) lies in that announced test family.

**Important distinction:** the eight-point paper's public text identifies its result as a disproof of Conjecture 14, not Conjecture 13. Cohn–Woo Conjecture 13 is the ten-point S³ statement; Conjecture 14 is the eight-point S² statement. A separately reported private communication that Henry Cohn had already supplied the authors with a Conjecture 13 counterexample has not been independently documented in the public paper. This repository therefore does not assert that the eight-point paper itself proves Conjecture 13 was preempted. The project is archived because originality/priority is not established and the broader method is no longer a persuasive independent novelty claim.

## What was obtained

For
\[
f(r)=(4-r)^3+\alpha(4-r)^{17},\qquad
\alpha=\frac{4782969}{66081734537108}>0,
\]
the Petersen code P and orthogonal-pentagon code O have equal exact energy, while the antipodal regular 4-simplex A={±v₁,…,±v₅} has lower energy:
\[
E(P)=E(O)=\frac{12868329110238455}{33040867268554},
\quad
E(A)=\frac{105135981563924179885}{270670784663994368},
\]
\[
E(P)-E(A)=\frac{16551206302896675}{15921810862587904}>1.
\]
This is an exact counterexample calculation to the two-ground-state assertion, but **no priority claim is made**.

Additional certified work is recorded in [research/v2/RESEARCH.md](research/v2/RESEARCH.md) and [research/PRIOR_ART_AUDIT.md](research/PRIOR_ART_AUDIT.md):

- Exact uniqueness of A among configurations containing a regular simplex.
- Exact tangent-Hessian inertia (24,0,6), six rotational zero modes, and a strict local-minimum certificate modulo rotations/relabeling in orbit radius 1/25000.
- A standard two-point LP lower bound 382.6692103 and a feasible-measure upper cap 382.6744141623 on what that LP method can prove; both are below E(A), so the two-point method cannot certify A.
- A near-inner-product interval condition sufficient to put a configuration in the certified local neighborhood.
- A continuous three-point certificate giving E(X)≥1941/5=388.2 for every ten-point configuration.
- A strengthened three-point branch: if any pair has inner product at least 3/5, then E(X)≥29134/75≈388.4533>E(A). Thus any competitor with energy at most E(A) has all pairwise inner products below 3/5.
- A level-two Boolean/Lasserre certificate on the finite 20-site host A∪P, with 140 symmetry orbits and 211 moment rows, whose unique orbit-averaged optimum is A. This is only a finite-host result.
- Exact integer-exponent threshold checks for two specified mixing families: j=3 threshold k=14 and j=4 threshold k=31.
- Exact shell/localization certificates.

## What was not proved

- A is **not** proved to be the global minimizer among all ten-point configurations on S³.
- The continuous three-point lower bound 388.2 is below E(A)≈388.42752 and is not sharp enough to identify the global minimizer.
- The finite-host moment certificate does not control configurations with points outside A∪P.
- The second assertion of Conjecture 13, concerning sharpness of the three-point bound, is not settled.
- No Lean formalization was produced for this project.

## Reproducibility

The original exact checks are in `scripts/`. The new continuous three-point and integer-family verifiers and their data are archived under `research/v2/`; shell-localization verifiers and data are under `research/v2-localization/`. The three-point verifier requires Python 3, NumPy, and SymPy; the remaining included exact verifiers use the Python standard library.

The supplied research ZIP was replayed on 3 December 2026. All of the following exited successfully:

~~~bash
python certificate.py
python two_point.py
python v2/verify_three.py
python v2/verify_three.py 392 0.6
python v2/verify_families.py
python v2-localization/verify_shell.py
~~~

The finite-host verifier was also replayed successfully in the supplied ZIP using its accompanying `four_host_certificate.json`. That large certificate payload is preserved in the original supplied archive; see [research/v2/ARTIFACT_MANIFEST.md](research/v2/ARTIFACT_MANIFEST.md) for the exact publication inventory.

## Primary references

1. H. Cohn and J. Woo, “Three-point bounds for energy minimization,” *J. Amer. Math. Soc.* 25 (2012), 929–958, especially §5.3, Conjectures 13–15. [DOI](https://doi.org/10.1090/S0894-0347-2012-00737-1) · [AMS paper](https://www.ams.org/jams/2012-25-04/S0894-0347-2012-00737-1/S0894-0347-2012-00737-1.pdf).
2. L. Kryvonos, L. Liehr, and M. A. Taylor, “Energy minimization for eight points on the sphere,” arXiv:2609.22077 (2026). [arXiv](https://arxiv.org/abs/2609.22077).
