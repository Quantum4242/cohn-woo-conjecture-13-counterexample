**ARCHIVED / NO NOVELTY CLAIM.** Version 2 of arXiv:2609.22077 states Theorem 1.4 (H. Cohn [8]), exactly the existence of a completely monotonic potential on (0,4] for which neither ten-point S³ candidate minimizes. The supplementary certificates below are retained as technical records only; they do not establish priority or global optimality.\n\n# A continuous three-point bound and a finite four-point certificate

This addendum uses the fixed potential and unordered-pair convention of the repository. Write
\[
F(t)=(2+2t)^3+\alpha(2+2t)^{17},\qquad
\alpha=4782969/66081734537108.
\]
The candidate A is the diplo-simplex. The global minimum on the full sphere is between 388.2 and
\[
E(A)=105135981563924179885/270670784663994368\approx388.42751978.
\]

## Three-point theorem on the full sphere

For dimension four, define R_k(u,v,t) by R_0=1, R_1=t-uv, and
\[
(k+1)R_{k+1}=(2k+1)(t-uv)R_k-k(1-u^2)(1-v^2)R_{k-1}.
\]
These are homogenized Legendre kernels on the sphere of directions orthogonal to an anchor. For any real polynomial p, the sum over x,y,z of p(x·y)p(x·z)R_k(x·y,x·z,y·z) is nonnegative. This follows from the spherical-harmonic addition formula at each anchor and a squared-norm identity. This is the rank-one form of Cohn–Woo, Theorem 5.

Each row in a block of `three_factors.json` defines p(s)=10⁻⁶Σᵢ bᵢTᵢ(s), with Tᵢ Chebyshev polynomials of the first kind. Thus every SDP block is an exact rational sum of outer products. The verifier includes cyclic averaging and all repeated-index corrections. Exact polynomial residuals are converted to tensor Bernstein coefficients; coefficient lower bounds are rounded downward to multiples of 2⁻³⁰ and subdivided by de Casteljau with downward integer rounding. No test-grid interpolation or approximate PSD decision enters the certificate.

The resulting inequalities on the Gram-feasible domain are
\[
B(u,v,t)\ge1941/5=388.2,
\]
and
\[
\max(u,v,t)\ge3/5\Longrightarrow B(u,v,t)\ge392.
\]
Averaging over the 120 unordered triples gives E(X)≥1941/5 for every ten-point configuration. A fixed pair occurs in eight triples, so if any pair has inner product at least 3/5,
\[
E(X)\ge(14/15)(1941/5)+(1/15)392=29134/75\approx388.4533>E(A).
\]
Hence every configuration with energy at most E(A) has all pairwise inner products strictly below 3/5. This cutoff still leaves substantial intervals and does not force the inner products into the three target neighborhoods.

## Independent level-two Lasserre model on a finite host

For the separate finite problem, take the 20-site host A∪P. The Boolean moment matrix has 211 indices (empty set, singletons, and pairs); the five-simplex-label permutation group gives 140 orbits of subsets through size four. The exact dual certificate combines Boolean marginal identities with 32 verified PSD quadratic forms and rational lower enclosures for cross inner products involving √6. In orbit coordinates, all residual coefficients on absolute-deviation variables exceed 3/100. The unique orbit-averaged optimum is the indicator moments of A. Thus, among ten-subsets of these 20 sites, equality forces A.

**Limitation:** this finite-host result gives no exclusion for configurations containing points outside A∪P. It is not a full-sphere uniqueness theorem.

## Mixing interval and integer exponents

Let P_k,O_k,A_k be the degree-k energies. Exact recurrence calculations give, for j=3 and k=17, the open interval
\[
0<\alpha<39182082048/440048186754261085
\]
on which A has lower energy than both P and O. At the equal-energy coefficient, the exact integer-family checks give thresholds:
- j=3: k≥14;
- j=4: k≥31.

These are statements only for the two specified exponent families, not a classification of all completely monotonic potentials.

## Replay

From the research/v2 directory:
~~~bash
python verify_three.py
python verify_three.py 392 0.6
python verify_families.py
~~~
The continuous verifier requires NumPy and SymPy. The finite-host verifier additionally requires `four_host_certificate.json`, retained in the original supplied ZIP. Shell certificates are in `research/v2-localization/` and use NumPy and SymPy.

## What remains open in this project

The continuous four-point optimum, sharpness of the continuous three-point bound for this potential, and exclusion of all configurations outside the finite host remain undecided. The global minimizer on the full ten-point configuration space has not been identified.
