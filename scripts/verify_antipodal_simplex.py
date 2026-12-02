"""Exact checks for the antipodal simplex. Run with standard Python 3."""
from fractions import Fraction as Q
from itertools import combinations

alpha = Q(4782969, 66081734537108)


def potential(g):
    b = 2 + 2*g
    return b**3 + alpha*b**17


def first(g):
    b = 2 + 2*g
    return 6*b**2 + 34*alpha*b**16


def second(g):
    b = 2 + 2*g
    return 24*b + 1088*alpha*b**15


def pentagons(k):
    a, b = 2, 3
    for _ in range(k):
        a, b = b, 3*b-a
    return 10*a + 25*2**k


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def schur_inertia(h):
    positive = negative = 0
    while any(any(row) for row in h):
        idx = next((i for i in range(len(h)) if h[i][i]), None)
        require(idx is not None, "certificate needs a two-dimensional pivot")
        pivot = h[idx][idx]
        positive += int(pivot > 0)
        negative += int(pivot < 0)
        rest = [i for i in range(len(h)) if i != idx]
        h = [[h[i][j]-h[i][idx]*h[idx][j]/pivot for j in rest] for i in rest]
    return positive, negative, len(h)


def certify():
    p = 30*potential(Q(1,6)) + 15*potential(Q(-2,3))
    o = pentagons(3) + alpha*pentagons(17)
    energy = 20*(potential(Q(1,4))+potential(Q(-1,4))) + 5*potential(-1)
    require(p == o and p-energy > 1, "energy check failed")
    # Point i is sign * sqrt(5)/2 * (e_a - 1/5).
    points = [(a,s) for s in [1,-1] for a in range(5)]
    bases = []
    for a,_ in points:
        others = [j for j in range(5) if j != a]
        bases.append([[int(k == j)-int(k == others[-1]) for k in range(5)]
                      for j in others[:-1]])
    h = [[Q(0) for _ in range(30)] for _ in range(30)]
    # Projected first derivative divided by sqrt(5)/2.
    grad = [Q(0) for _ in range(30)]
    for i,j in combinations(range(10),2):
        a,s = points[i]
        b,t = points[j]
        g = Q(s*t*(5*int(a==b)-1),4)
        d, dd = first(g), second(g)
        entries = [(3*i+m, t*v[b]) for m,v in enumerate(bases[i])]
        entries += [(3*j+m, s*v[a]) for m,v in enumerate(bases[j])]
        for row, vr in entries:
            grad[row] += d*vr
            for col, vc in entries:
                h[row][col] += Q(5,4)*dd*vr*vc
        for m in range(3):
            for n in range(3):
                for k in [i,j]:
                    h[3*k+m][3*k+n] -= d*g*dot(bases[k][m],bases[k][n])
                cross = d*dot(bases[i][m],bases[j][n])
                h[3*i+m][3*j+n] += cross
                h[3*j+n][3*i+m] += cross
    require(all(v==0 for v in grad), "nonstationary")
    require(schur_inertia(h)==(24,0,6),"unexpected inertia")
    shifted = [row.copy() for row in h]
    for k in range(10):
        for m in range(3):
            for n in range(3):
                shifted[3*k+m][3*k+n] -= 3*dot(bases[k][m],bases[k][n])
    require(schur_inertia(shifted)==(24,6,0),"spectral gap")
    # Unit-speed product geodesic at distance <= 1/25000 from A.
    b = Q(51,20)
    require(Q(5,2)+Q(4,25000) < b, "inner product range")
    first_bound = 6*b**2+34*alpha*b**16
    second_bound = 24*b+1088*alpha*b**15
    third_bound = 48+32640*alpha*b**14
    require(first_bound+3*second_bound+third_bound < 2000, "third derivative")
    require(Q(3,2)-Q(36*2000,6*25000)>1,"Taylor remainder")
    print("E(A) =",energy)
    print("E(P) = E(O) =",p)
    print("Exact improvement =",p-energy)
    print("Tangent gradient zero. Hessian inertia (+,-,0) = (24,0,6).")
    print("Every positive Hessian eigenvalue exceeds 3; orbit radius = 1/25000.")


if __name__ == '__main__':
    certify()
