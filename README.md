# Research archive: Cohn–Woo Conjecture 13 (paused)

**Status: PAUSED — priority and originality not established.** This repository records an explicit candidate counterexample and supplementary exact certificates. It must not be presented as a first disproof or as a solution of the full minimization problem until the priority question is resolved from primary sources.

This repository studies ten-point energy minimization on S³ in R⁴, not the classical Thomson problem on S².

## Main result

For the completely monotonic potential
\[
 f(r)=(4-r)^3+\alpha(4-r)^{17},\qquad
 \alpha=\frac{4782969}{66081734537108}>0,
\]
the Petersen code P and the code O consisting of two regular pentagons in orthogonal planes have equal energy. The antipodal regular-simplex configuration A={±v₁,…,±v₅}, with vᵢ·vⱼ=−1/4 for i≠j, has strictly smaller energy:
\[
 E(P)=E(O)=\frac{12868329110238455}{33040867268554},
\]
\[
 E(A)=\frac{105135981563924179885}{270670784663994368},
\]
\[
 E(P)-E(A)=\frac{16551206302896675}{15921810862587904}>1.
\]
Therefore neither configuration named in the first assertion of Cohn–Woo Conjecture 13 minimizes energy for every completely monotonic potential.

A separate exact six-point great-circle perturbation gives E′(0)=0 and
\[
 E′′(0)=−\frac{22861859216350}{2915370641343}<0,
\]
so the Petersen code is not even a local minimum for this potential. A is certified to be a strict local minimum modulo rotations and relabeling in an explicit neighborhood. This is not a global-minimality proof.

## Supplementary research certificates (December 2026)

See [research/v2/RESEARCH.md](research/v2/RESEARCH.md). The new certified results are:

1. A continuous three-point inequality on the full sphere gives a universal lower bound 1941/5 = 388.2 for the ten-point energy.
2. A strengthened branch shows that if any pair has inner product at least 3/5, then the energy is at least 29134/75, strictly larger than E(A). Every configuration with energy at most E(A) therefore has all pairwise inner products below 3/5.
3. An independent level-two Boolean/Lasserre moment certificate on the finite 20-site host A∪P proves that its orbit-averaged moment solution is uniquely the indicator moments of A. This is a finite-host result only; it does not exclude points outside that host.
4. Exact one-parameter comparisons for integer powers give thresholds k≥14 and k≥31 in two specified exponent families.

These calculations document technical work, but technical work alone does not establish originality or publication-level novelty. They do not complete global classification on S³. The continuous four-point optimization, sharpness of the continuous three-point bound for this potential, and exclusion of configurations outside the finite host remain unresolved.

**Priority clarification.** The 2026 paper [Energy minimization for eight points on the sphere](https://arxiv.org/abs/2609.22077) explicitly disproves Cohn–Woo Conjecture 14, which concerns eight points on S² and square antiprisms. The original Cohn–Woo Conjecture 13 is a distinct statement about ten points on S³ and the Petersen/orthogonal-pentagon pair. The eight-point paper alone therefore does not establish that this exact ten-point statement was preempted. A separate report that Henry Cohn communicated a Conjecture 13 counterexample to the eight-point paper's authors is not documented in that paper's published text and requires a primary source. Until that is checked, this repository makes no priority claim.

## Reproduce the original certificates

Requires Python 3 (standard library only):

~~~bash
python scripts/verify_antipodal_simplex.py
python scripts/verify_petersen_instability.py
python scripts/verify_two_point_lp.py
~~~

The first two check the exact energy/Hessian claims. The third gives supplementary exact bounds for the standard two-point LP.

## Scope and limitations

- The first (two-ground-state) assertion of Conjecture 13 is disproved by one explicit completely monotonic potential.
- The global minimizer among all ten-point configurations on S³ is not identified.
- No claim is made that A is globally optimal.
- The second assertion concerning sharpness of the three-point bound is not settled.
- No Lean formalization is included. The supplied proof architecture uses exact rational and Bernstein certificates.

## Reference

H. Cohn and J. Woo, “Three-point bounds for energy minimization,” *Journal of the American Mathematical Society* 25 (2012), no. 4, 929–958. [DOI: 10.1090/S0894-0347-2012-00737-1](https://doi.org/10.1090/S0894-0347-2012-00737-1), Conjecture 13, §5.3, p. 951.
