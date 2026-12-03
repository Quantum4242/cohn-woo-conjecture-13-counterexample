# Supplementary research record v2: continuous three-point bound and finite-host certificate

**Research status: paused.** The certificates below document computations and inequalities from the supplied archive; they do not establish priority, originality, or a full solution. No claim of first disproof is made.

**Snapshot:** 3 December 2026. This note records the follow-up certificates and their limitations. It does not replace the original counterexample note.

## 1. Fixed setting

Use the same completely monotonic potential and unordered-pair convention:
\[
F(t)=(2+2t)^3+\alpha(2+2t)^{17},\qquad
\alpha=\frac{4782969}{66081734537108}.
\]
The candidate A is the regular 4-simplex and its antipode, with
\[
E(A)=\frac{105135981563924179885}{270670784663994368}
\approx388.427519779935.
\]
The lower bound below is not a proof that A is globally optimal.

## 2. Continuous three-point certificate on the full sphere

For dimension four define
\[
R_0=1,\quad R_1=t-uv,
\]
\[
(k+1)R_{k+1}=(2k+1)(t-uv)R_k-k(1-u^2)(1-v^2)R_{k-1}.
\]
These are homogenized Legendre kernels for directions orthogonal to an anchor. The spherical-harmonic addition formula gives a nonnegative ordered triple sum for every real polynomial p:
\[
\sum_{x,y,z}p(x\cdot y)p(x\cdot z)
R_k(x\cdot y,x\cdot z,y\cdot z)\ge0.
\]
The certificate represents the polynomial blocks as rational sums of outer products, with Chebyshev coefficients stored as integer vectors scaled by 10⁻⁶. Repeated-index corrections are included before averaging over unordered triples.

Exact tensor-Bernstein lower bounds and de Casteljau subdivision with downward integer rounding certify, on the Gram-feasible domain,
\[
B(u,v,t)\ge1941/5=388.2.
\]
A strengthened branch certifies
\[
\max(u,v,t)\ge3/5\Longrightarrow B(u,v,t)\ge392.
\]
Averaging over the 120 unordered triples of a ten-point configuration gives E(X)≥1941/5. If one pair has inner product at least 3/5, it occurs in eight triples, whence
\[
E(X)\ge\frac{14}{15}\frac{1941}{5}+\frac1{15}392
=\frac{29134}{75}\approx388.4533>E(A).
\]
Thus every configuration with E(X)≤E(A) has all pairwise inner products strictly below 3/5.

**Interpretation:** this is a full-sphere exclusion region, but it does not force all inner products into small neighborhoods of −1, −1/4, 1/4. Therefore it does not yet activate the earlier near-orbit classification argument.

## 3. Independent level-two moment certificate on a finite 20-site host

Let the finite host be A∪P, the ten antipodal-simplex sites and ten Petersen sites. Allow all subsets of this host, including pairs above the continuous cutoff. The Boolean moment matrix has 211 indices (empty set, singletons, pairs). Simultaneous permutation of the five simplex labels gives 140 orbits of subsets of size at most four.

The exact dual certificate combines Boolean marginal identities, 32 verified positive-semidefinite quadratic forms, and rational lower enclosures for cross inner products involving √6. In orbit coordinates every coefficient of the absolute-deviation variables exceeds 3/100. Hence the finite-host relaxation has a unique orbit-averaged optimal moment vector: the indicator moments of A. In particular, among ten-subsets of these 20 sites, equality forces A.

**Critical limitation:** the host is finite and fixed. This certificate says nothing by itself about configurations containing points outside A∪P. It is not a full-sphere uniqueness theorem.

## 4. Integer-exponent families

For the degree-k component (4−r)^k, exact recurrence calculations compare the energies of A, P and O. In the two specified mixing families based on j=3 and j=4, the checked thresholds are:
- j=3: the strict comparison holds exactly for integer k≥14;
- j=4: the strict comparison holds exactly for integer k≥31.

These are statements about those explicit exponent families, not a classification of all completely monotonic potentials.

## 5. Localization shell checks

The localization package contains two exact shell certificates, cap.json and unpaired.json, with a standard-library verifier. The replay reports terminal box counts 154, 1124, 28 and 197 across the certified branches. These checks support the polynomial inequalities on their stated domains; they do not close the global-classification gap.

## 6. Replay record

The uploaded ZIP research snapshot was replayed under Python 3 before this note was committed. The following commands exited successfully from its outputs directory. This GitHub update currently commits the research summary; the verifier source files and certificate data from the ZIP have not yet been mirrored into the repository, so these commands are replay instructions for the supplied archive, not yet commands runnable from the repository checkout:

~~~bash
python certificate.py
python two_point.py
python v2/verify_three.py
python v2/verify_three.py 392 0.6
python v2/verify_four_host.py
python v2/verify_families.py
python v2-localization/verify_shell.py
~~~

Key outputs: the original exact energy/Hessian and two-point certificates passed; the continuous three-point bounds 1941/5 and 392 passed; the finite-host certificate reported 140 orbits, 211 rows, and all reduced coefficients greater than 3/100; integer-family and localization checks passed. The continuous three-point replay requires NumPy and SymPy; the other exact verifiers use only the standard library. The optional numerical optimizer is not part of the proof certificate.

## 7. Priority and interpretation

The 2026 eight-point paper (arXiv:2609.22077) explicitly treats Cohn–Woo Conjecture 14 for eight points on S². Cohn–Woo Conjecture 13 is the separate ten-point S³ statement. The published eight-point paper by itself does not prove that the exact Conjecture 13 statement was previously refuted. A reported private communication from Henry Cohn about a Conjecture 13 counterexample is not stated in the paper's public text and needs independent primary-source confirmation. Accordingly, this archive makes no priority claim and should remain paused pending that check.

## 8. What remains unresolved

This package does not prove:
1. A is globally minimizing among all ten-point configurations on S³;
2. every competitor with energy at most E(A) has all inner products near −1, −1/4, 1/4;
3. the continuous three-point bound is sharp for this potential;
4. the continuous four-point optimization is solved;
5. the second assertion of Cohn–Woo Conjecture 13 is false.

The strongest justified description is: **an exact counterexample to the first assertion of Conjecture 13, supplemented by a certified continuous three-point lower bound, a full-sphere pairwise cutoff, and a unique finite-host moment certificate.**

## References

- H. Cohn and J. Woo, “Three-point bounds for energy minimization,” *J. Amer. Math. Soc.* 25 (2012), 929–958, especially Theorem 5 and §5.3. [DOI](https://doi.org/10.1090/S0894-0347-2012-00737-1).
- N. M. Leijenhorst, doctoral thesis, §§8.2–8.6, for the union-moment/Lasserre framework used as background for the finite-host relaxation.
