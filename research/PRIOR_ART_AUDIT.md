# Prior-art audit and archival decision

**Date:** 3 December 2026  
**Decision:** archive this project; do not submit it or claim priority.

## 1. Exact overlap: Theorem 1.4 in arXiv:2609.22077v2

The user supplied a screenshot of v2 of Kryvonos, Liehr, and Taylor, *Energy minimization for eight points on the sphere*. It displays:

> **Theorem 1.4 (H. Cohn [8]).** There exists a completely monotonic function \(v\) on \((0,4]\) such that neither the Petersen code nor the orthogonal pentagon code minimizes \(E_v\) among all configurations of ten distinct points on \(S^3\).

This is the same ten-point \(S^3\) two-ground-state assertion as the first part of Cohn–Woo Conjecture 13. It is an exact statement-level overlap, not an analogy with the eight-point square-antiprism problem. The theorem explicitly attributes the result to H. Cohn [8]. Therefore the existential counterexample result was already known to H. Cohn and acknowledged in the v2 paper. Our project cannot claim the first disproof.

The theorem only negates the first assertion of Conjecture 13. It does not, by itself, decide the separate assertion that the three-point bounds are always sharp.

## 2. The same paper's distinct eight-point results

The paper's principal results and its counterexample section concern Cohn–Woo Conjecture 14: eight points on \(S^2\), with square antiprisms. These results must be kept distinct from Theorem 1.4. The v2 paper's Section 1.4, “Use of large language models,” credits GPT-6 Astra with the main ideas for Theorems 1.1–1.3 and describes the authors' work on understanding and simplifying the proofs, reducing numerical certificates, Lean verification, and extending the computer-assisted Riesz result. The counterexamples in the paper's square-antiprism section are for the eight-point problem, not the ten-point Conjecture 13.

Thus:
- Theorem 1.4 is the direct prior result for our ten-point target, credited to H. Cohn.
- Theorem 1.3 and the paper's counterexample section concern the separate eight-point target.
- The paper's SDP, Hermite-minorant, certificate, and Lean workflow is important methodological prior art, but it is not the source of our specific ten-point numerical witness.

## 3. Original Cohn–Woo reduction and our chosen potential

Cohn and Woo, §5.3, state that to prove Conjecture 13 it would suffice to check mixed potentials
\[
f(r)=(4-r)^j+\alpha_{j,k}(4-r)^k,
\]
where \(3\le j\le6\), \(k\ge7\), and \(\alpha_{j,k}>0\) is chosen to make the Petersen and orthogonal-pentagon codes have equal energy.

Our selected potential has \((j,k)=(3,17)\) and its coefficient is chosen by precisely that equal-energy condition. It is an explicit exact witness within the test family already singled out by the original authors. We have not established whether this particular witness coincides with H. Cohn's witness in Theorem 1.4. We therefore record the exact construction but make no novelty claim for the counterexample phenomenon or for this particular witness.

## 4. What our project actually computed

For
\[
f(r)=(4-r)^3+\alpha(4-r)^{17},\qquad
\alpha=\frac{4782969}{66081734537108},
\]
we computed exact rational energies for the Petersen code \(P\), orthogonal-pentagon code \(O\), and the antipodal regular-simplex configuration \(A\), obtaining
\[
E(P)=E(O)>E(A).
\]
The exact values and derivation remain in paper.tex, proofs/PROOFS.md, and scripts/.

The supplementary research archive records:
- a six-point great-circle instability direction at the Petersen code, with exact negative second variation;
- exact tangent-Hessian inertia and a local-minimum certificate for \(A\), modulo rotations and relabeling;
- two-point LP certificates, which do not reach \(E(A)\);
- a continuous three-point lower bound \(1941/5=388.2\);
- a high-inner-product exclusion: if any pair has inner product at least \(3/5\), then the energy is at least \(29134/75>E(A)\);
- a level-two Boolean/Lasserre certificate on the finite 20-site host \(A\cup P\), with 140 symmetry orbits and 211 moment rows;
- integer-exponent threshold checks in two restricted families;
- exact shell/localization certificates.

These are nontrivial technical calculations, but none proves that \(A\) is the global minimizer among all ten-point configurations on \(S^3\). The three-point lower bound is below \(E(A)\), and the finite-host result does not control points outside the host. No Lean formalization was completed.

## 5. Final disposition

The existential disproof of Conjecture 13's first assertion is already credited to H. Cohn in Theorem 1.4 of the v2 paper. Our explicit rational witness and auxiliary certificates are preserved as an independently reproducible research record, subject to the artifact-mirroring limitation documented in the manifest.

No first-discovery claim, global-minimizer claim, or claim to have settled the second assertion of Conjecture 13 is made. The project is archived and no further research or submission is planned.
