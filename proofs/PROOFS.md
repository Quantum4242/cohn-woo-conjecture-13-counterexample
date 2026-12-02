# Mathematical certificates

## 1. The potential and the equal-energy coefficient

Write
\[
\Phi(t)=f(2-2t)=(2+2t)^3+\alpha(2+2t)^{17}.
\]
For the degree-\(m\) component \((4-r)^m\), the Petersen code has energy
\[
P_m=30(7/3)^m+15(2/3)^m.
\]
For two regular pentagons in orthogonal planes, let
\[
\rho_\pm=(3\pm\sqrt5)/2,\qquad S_m=\rho_+^m+\rho_-^m.
\]
Since \(S_0=2\), \(S_1=3\), and \(S_m=3S_{m-1}-S_{m-2}\), its energy is
\[
O_m=10S_m+25\,2^m.
\]
Consequently
\[
\alpha=\frac{O_3-P_3}{P_{17}-O_{17}}
=\frac{4782969}{66081734537108}>0,
\]
which makes the two candidate energies equal.

## 2. The antipodal regular simplex

In the sum-zero subspace of \(\mathbb R^5\), set
\[
v_a=\frac{\sqrt5}{2}(e_a-\tfrac15\mathbf1),\qquad
A=\{\pm v_1,\ldots,\pm v_5\}.
\]
Then \(v_a\cdot v_b=-1/4\) for \(a\ne b\). The 45 unordered pairs in \(A\)
consist of five antipodal pairs with inner product \(-1\), twenty pairs
with inner product \(1/4\), and twenty with inner product \(-1/4\). Hence
\[
E(A)=5\Phi(-1)+20\Phi(1/4)+20\Phi(-1/4).
\]
The exact arithmetic check in `scripts/verify_antipodal_simplex.py` verifies
\[
E(P)=E(O)=\frac{12868329110238455}{33040867268554},
\]
\[
E(A)=\frac{105135981563924179885}{270670784663994368},
\]
and
\[
E(P)-E(A)=\frac{16551206302896675}{15921810862587904}>1.
\]

## 3. Complete monotonicity

For \(0<r\le4\),
\[
(-1)^n f^{(n)}(r)=
\sum_{q\in\{3,17\},\ q\ge n}
 c_q\frac{q!}{(q-n)!}(4-r)^{q-n}\ge0,
\]
where \(c_3=1\) and \(c_{17}=\alpha>0\). Terms with \(n>q\) vanish.
Thus this is one of the completely monotonic mixed potentials explicitly
specified in Cohn–Woo's reduction for Conjecture 13.

## 4. Six-point instability of the Petersen code

For \(1\le a<b\le5\), let
\[
p_{ab}=\sqrt{5/6}(e_a+e_b-\tfrac25\mathbf1).
\]
The six nonzero tangent vectors are
\[
\begin{array}{c|c}
 ab&u_{ab}\\\hline
12&(0,0,1,-1,0)\\
13&(0,-1,0,1,0)\\
14&(0,1,-1,0,0)\\
25&(0,0,-1,1,0)\\
35&(0,1,0,-1,0)\\
45&(0,-1,1,0,0)
\end{array}
\]
and all other \(u_{ab}\) are zero. Each nonzero vector has coordinate sum
zero and satisfies \((u_{ab})_a+(u_{ab})_b=0\), so
\(p_{ab}\cdot u_{ab}=0\). Define
\[
x_{ab}(t)=\cos(\|u_{ab}\|t)p_{ab}
+\frac{\sin(\|u_{ab}\|t)}{\|u_{ab}\|}u_{ab},
\]
with fixed points when \(u_{ab}=0\). This preserves the unit-sphere
constraint exactly.

For a pair \(e\ne f\), put \(s_{ef}(t)=2-2x_e(t)\cdot x_f(t)\). Then
\[
E''(0)=\sum_{e<f}\left[f''(s_{ef})(s'_{ef})^2
+f'(s_{ef})s''_{ef}\right],
\]
where
\[
s'_{ef}=-2(u_e\cdot p_f+p_e\cdot u_f),
\]
\[
s''_{ef}=2(p_e\cdot p_f)(\|u_e\|^2+\|u_f\|^2)-4u_e\cdot u_f.
\]
Although the individual first derivatives contain \(\sqrt{5/6}\), their
sum vanishes and every term in the second derivative is rational. The script
`scripts/verify_petersen_instability.py` checks exactly that
\[
E'(0)=0,\qquad
E''(0)=-\frac{22861859216350}{2915370641343}<0.
\]
Thus the Petersen code is not a local minimizer for this potential.

## 5. Local stability of the antipodal simplex

The exact tangent Hessian at \(A\), represented in rational tangent bases,
has inertia \((24,0,6)\) in (positive, negative, zero) order. The six zero
directions are infinitesimal rotations. The shifted Hessian \(H-3M\), where
\(M\) is the tangent metric, has inertia \((24,6,0)\), so all 24 normal
Hessian eigenvalues exceed 3. The same script bounds the third derivative
along unit-speed product geodesics and verifies the Taylor remainder bound
for orbit distance \(r\le1/25000\). It obtains
\[
E(X)\ge E(A)+r^2.
\]
This proves strict local minimality modulo orthogonal transformations and
relabeling. It does not prove global minimality.

## 6. What is and is not concluded

The strict inequality \(E(A)<E(P)=E(O)\) refutes the first assertion of
Conjecture 13. No global classification of all ten-point configurations is
claimed. No conclusion is drawn here about whether the three-point bound in
the second assertion is sharp for the actual minimizer.
