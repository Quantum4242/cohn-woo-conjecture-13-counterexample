# A counterexample to Cohn–Woo Conjecture 13

**Status:** preliminary research note; exact rational certificates included.

This repository records an explicit counterexample to the first assertion of
Conjecture 13 in Henry Cohn and Jeechul Woo, *Three-point bounds for energy
minimization*, J. Amer. Math. Soc. **25** (2012), 929–958, §5.3, p. 951.
The conjecture concerns **ten points on** \(S^3\subset\mathbb R^4\), not the
classical Thomson problem for ten points on \(S^2\).

## Main result

Consider the completely monotonic potential

\[
 f(r)=(4-r)^3+\alpha(4-r)^{17},\qquad
 \alpha=\frac{4782969}{66081734537108}>0.
\]

The coefficient is chosen so that the Petersen code and the code formed by
two regular pentagons in orthogonal 2-planes have exactly equal energy. An
explicit third configuration, consisting of the five vertices of a regular
4-simplex and their five antipodes, has strictly smaller energy:

\[
 E(P)=E(O)=\frac{12868329110238455}{33040867268554},
\]

\[
 E(A)=\frac{105135981563924179885}{270670784663994368},
\]

\[
 E(P)-E(A)=\frac{16551206302896675}{15921810862587904}>1.
\]

Thus neither of the two configurations named in Conjecture 13 minimizes this
potential among all ten-point configurations on \(S^3\). This disproves the
conjecture's two-ground-state assertion.

A second exact certificate gives a six-point great-circle perturbation of the
Petersen code with

\[
 E'(0)=0,\qquad
 E''(0)=-\frac{22861859216350}{2915370641343}<0,
\]

so the Petersen code is not even a local minimum for this potential.

The antipodal-simplex configuration is also certified to be a strict local
minimum modulo orthogonal transformations and relabeling, in an explicit
neighborhood. This is a local result, **not** a proof of global optimality.

## Reproduce the exact checks

Requires Python 3 only; all scripts use the standard library and exact
`fractions.Fraction` arithmetic.

```bash
python scripts/verify_antipodal_simplex.py
python scripts/verify_petersen_instability.py
python scripts/verify_two_point_lp.py
```

The first script checks the exact energy comparison, the tangent Hessian
inertia of the antipodal simplex, and the stated local Taylor bound. The
second checks the six-point negative second variation. The third is
supplementary: it gives exact certificates bounding the standard two-point
linear-programming relaxation; it is not needed to disprove Conjecture 13.

## Scope and limitations

- The counterexample refutes the first assertion of Conjecture 13 for one
  explicitly specified completely monotonic potential.
- It does **not** identify the global minimizer among all ten-point
  configurations on \(S^3\).
- It does **not** prove that the three-point bound in the second assertion
  of Conjecture 13 fails; that question is not settled here.
- No Lean formalization is included. The supplied checks are exact-arithmetic
  Python certificates accompanied by the mathematical derivations in
  [`proofs/PROOFS.md`](proofs/PROOFS.md) and [`paper.tex`](paper.tex).

## Files

- `paper.tex` — concise mathematical note; author field intentionally blank.
- `proofs/PROOFS.md` — derivations and scope of the certificates.
- `scripts/verify_antipodal_simplex.py` — exact energy and local-minimum checks.
- `scripts/verify_petersen_instability.py` — exact six-point Hessian check.
- `scripts/verify_two_point_lp.py` — optional two-point LP certificates.

## Reference

H. Cohn and J. Woo, “Three-point bounds for energy minimization,” *Journal of
the American Mathematical Society* **25** (2012), no. 4, 929–958.
[DOI: 10.1090/S0894-0347-2012-00737-1](https://doi.org/10.1090/S0894-0347-2012-00737-1).
See Conjecture 13, §5.3, p. 951.
