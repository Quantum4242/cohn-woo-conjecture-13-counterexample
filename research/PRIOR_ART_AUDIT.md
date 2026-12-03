# Prior-art audit and archival decision

**Date:** 3 December 2026  
**Decision:** archive this project; do not submit it or claim priority.

## 1. The two Cohn–Woo conjectures must not be conflated

Cohn and Woo's 2012 paper, §5.3, states:

- **Conjecture 13:** ten points in S³. For every completely monotonic potential, either the Petersen code or the orthogonal-pentagon code minimizes energy; moreover, the three-point bounds are sharp for whichever code is optimal.
- **Conjecture 14:** eight points in S². For every completely monotonic potential, some square antiprism minimizes energy; moreover, the three-point bounds are sharp.

These are distinct statements, dimensions, point counts, and candidate families. The original paper also states Conjecture 15, a broader proposed principle about k-point sharpness.

## 2. What the 2026 eight-point paper actually proves

Kryvonos, Liehr, and Taylor, *Energy minimization for eight points on the sphere*, arXiv:2609.22077:

- Section 1.1 identifies the eight-point square-antiprism universality question as Cohn–Woo **Conjecture 14**.
- Theorems 1.1 and 1.2 prove global optimality of the square antiprism for logarithmic/Coulomb and stated Riesz ranges.
- Theorem 1.3 disproves the universal square-antiprism assertion for completely monotonic potentials.
- Section 8 supplies a concrete deformation of a square antiprism and several potential families giving counterexamples.
- Section 1.4, “Usage of Large Language Models,” says the main ideas for Theorems 1.1–1.3 came from GPT-6 Astra. The authors describe their work as digesting the proof, simplifying numerical certificates, Lean-verifying the certificates, and extending the all-Riesz result in the companion repository.
- Sections 2–6 explain the Hermite-minorant and three-point SDP strategy, rigorous certificates, and equality recovery; Section 9 describes the Lean formalization.

This is strong prior art for the *general method and style of research*. It does not, by its publicly stated theorem, prove the ten-point S³ Conjecture 13 false.

## 3. Why the present project nevertheless lacks a defensible novelty claim

Cohn–Woo §5.3 already says it would suffice to test mixed polynomial potentials
\[
(4-r)^j+\alpha_{j,k}(4-r)^k,\qquad 3\le j\le6,\quad k\ge7,
\]
with the coefficient chosen to equalize the two candidate energies. The project's selected potential has (j,k)=(3,17), exactly inside this proposed reduction. The antipodal-simplex competitor is also a highly structured, classical configuration. The main counterexample mechanism is therefore a direct attack on the specific low-dimensional test family highlighted by the original authors, rather than a new general method.

The project adds substantial exact calculations: an explicit third configuration, local Hessian certification, continuous three-point lower bounds, a pairwise cutoff, finite-host moment certificates, exponent thresholds, and shell localization. But these calculations do not identify the global minimizer on the full configuration space and do not establish the sharpness of the three-point bound.

A reported private communication that Henry Cohn had already given the eight-point paper's authors a counterexample to Conjecture 13 is not documented in the public text inspected here. It remains an unverified priority report, not a fact asserted by this audit. If independently confirmed, it would directly settle the priority issue; absent that confirmation, we still make no first-discovery claim.

## 4. Exact scope of the archived results

For the chosen potential, exact rational arithmetic establishes
\[
E(P)=E(O)>E(A),
\]
where A is the antipodal regular 4-simplex. Thus the two named candidates cannot both retain the claimed universal-minimizer property for this potential, assuming the supplied exact calculations.

The stronger follow-up certificates establish:
- global lower bound E(X)≥1941/5;
- if any pair has inner product ≥3/5, then E(X)≥29134/75>E(A);
- local strict minimality of A modulo rotations/relabeling in the certified neighborhood;
- exact uniqueness in the finite 20-site host A∪P under the stated level-two moment relaxation;
- exact threshold statements for two restricted integer-exponent families.

They do **not** establish:
- global optimality of A on all ten-point configurations in S³;
- sharpness of the continuous three-point bound;
- falsity of Conjecture 13's second assertion;
- a Lean proof.

## 5. Disposition

Keep the repository as a transparent mathematical research archive. Do not describe it as a first counterexample, a solution of Conjecture 13, or a paper-ready global-minimization result. No further research is planned in this repository.
