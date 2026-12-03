# Cohn–Woo Conjecture 13 — archived research record

**Status: ARCHIVED (3 December 2026).** The project is closed as a primary research direction. This repository preserves the explicit calculations and supplementary certificates, but makes no first-discovery or publication-priority claim.

## Decisive prior result: Theorem 1.4, attributed to H. Cohn

Version 2 of Kryvonos, Liehr, and Taylor, *Energy minimization for eight points on the sphere* (arXiv:2609.22077v2), contains:

> **Theorem 1.4 (H. Cohn [8]).** There exists a completely monotonic function \(v\) on \((0,4]\) such that neither the Petersen code nor the orthogonal pentagon code minimizes \(E_v\) among all configurations of ten distinct points on \(S^3\).

This is exactly the counterexample-existence statement needed to refute the **first assertion** of Cohn–Woo Conjecture 13. It is not merely the neighboring eight-point conjecture. The attribution to H. Cohn is explicit in the theorem heading. Consequently, the existence of a counterexample to the ten-point \(S^3\) two-ground-state assertion was already known to Cohn and is acknowledged in the paper. Our project cannot claim to be the first disproof.

The theorem does **not** by itself settle the second assertion of Conjecture 13, concerning sharpness of the three-point bounds. Nor does it identify the global minimizer for the ten-point problem.

## Distinguishing the paper's own eight-point results

The same paper also studies Cohn–Woo **Conjecture 14**, a different problem: eight points on \(S^2\), with a square-antiprism candidate family. Its own Theorems 1.1–1.3 and the counterexample section concern that eight-point problem. Section 1.4 of the v2 paper discloses that the main ideas for Theorems 1.1–1.3 came from GPT-6 Astra, while the authors focused on proof digestion, simplification, numerical-certificate reduction, Lean verification, and extensions.

This is important methodological prior art, but it should not be confused with Theorem 1.4: the latter is specifically the ten-point \(S^3\) statement and is attributed to H. Cohn.

## What this project independently records

For the explicit completely monotonic potential
\[
f(r)=(4-r)^3+\alpha(4-r)^{17},\qquad
\alpha=\frac{4782969}{66081734537108}>0,
\]
the Petersen code \(P\) and orthogonal-pentagon code \(O\) have equal exact energy, while the antipodal regular 4-simplex \(A=\{\pm v_1,\ldots,\pm v_5\}\) has strictly lower energy:
\[
E(P)=E(O)=\frac{12868329110238455}{33040867268554},
\]
\[
E(A)=\frac{105135981563924179885}{270670784663994368},
\]
\[
E(P)-E(A)=\frac{16551206302896675}{15921810862587904}>1.
\]

This is an explicit rational witness and a reproducible calculation in our archive. We have **not** established that this particular potential is the same witness used by H. Cohn, and we make no claim that it is new. Cohn–Woo §5.3 already reduces the universal assertion to mixed potentials
\[
(4-r)^j+\alpha_{j,k}(4-r)^k,\qquad 3\le j\le6,\quad k\ge7,
\]
with the coefficient chosen to equalize the two candidate energies. Our choice \((j,k)=(3,17)\) lies directly in that prescribed test family. This further limits the novelty of the construction.

## Supplementary technical work preserved

- Exact rational energy comparison for \(P\), \(O\), and \(A\).
- Exact six-point great-circle perturbation of the Petersen code, with \(E'(0)=0\) and
  \[
  E''(0)=-\frac{22861859216350}{2915370641343}<0.
  \]
- Exact tangent-Hessian analysis at \(A\): inertia \((24,0,6)\), six rotational zero modes, and a strict local-minimum certificate modulo rotations and relabeling in the stated small neighborhood.
- A standard two-point LP certificate whose lower bound and feasible-measure upper cap are both below \(E(A)\); this relaxation does not certify \(A\).
- A continuous three-point certificate giving \(E(X)\ge1941/5=388.2\) for every ten-point configuration.
- A strengthened three-point branch: if any pair has inner product at least \(3/5\), then \(E(X)\ge29134/75\approx388.4533>E(A)\). Hence any configuration with energy at most \(E(A)\) has all pairwise inner products below \(3/5\).
- A level-two Boolean/Lasserre moment certificate on the finite 20-site host \(A\cup P\), with 140 symmetry orbits and 211 moment rows. This is a finite-host result only.
- Exact threshold checks for two restricted integer-exponent families: \(j=3\) with threshold \(k\ge14\), and \(j=4\) with threshold \(k\ge31\).
- Exact shell/localization certificates.

These certificates show substantial technical work. They do not remove the prior-art issue and do not prove a global classification.

## What remains unproved

- \(A\) is **not** proved to be the global minimizer among all ten-point configurations on \(S^3\).
- The continuous three-point lower bound \(388.2\) is below \(E(A)\approx388.42752\).
- The finite-host moment certificate does not control configurations with points outside \(A\cup P\).
- The second assertion of Conjecture 13, concerning sharpness of the three-point bound, is not settled.
- No Lean formalization was produced for this project.

## Reproducibility and archive status

The original exact verifiers are in the scripts directory. The v2 research snapshot was replayed from the supplied archive on 3 December 2026. Not all v2 verifier sources and large certificate payloads have been mirrored into this GitHub checkout. See the artifact manifest; do not describe the current checkout as independently replayable for every v2 certificate.

paper.pdf is a historical unsubmitted draft and is superseded by this archival record. It should not be circulated as a novel paper. paper.tex is retained as a research record with its status corrected.

## References

1. H. Cohn and J. Woo, “Three-point bounds for energy minimization,” *J. Amer. Math. Soc.* 25 (2012), 929–958, especially §5.3, Conjectures 13–15. [DOI](https://doi.org/10.1090/S0894-0347-2012-00737-1) · [AMS paper](https://www.ams.org/jams/2012-25-04/S0894-0347-2012-00737-1/S0894-0347-2012-00737-1.pdf).
2. L. Kryvonos, L. Liehr, and M. A. Taylor, “Energy minimization for eight points on the sphere,” arXiv:2609.22077v2 (2026), Theorem 1.4 (H. Cohn [8]), §1.4, and the counterexample/Lean sections. [arXiv v2](https://arxiv.org/abs/2609.22077v2).
