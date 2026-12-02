"""Exact bounds on the standard two-point LP for ten points on S^3. Python 3."""
from fractions import Fraction as Q
from math import comb

ALPHA = Q(4782969, 66081734537108)
DEGREE = 17


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def normalized_u(t, degree):
    last, current = Q(0), Q(1)
    for _ in range(degree):
        last, current = current, 2*t*current-last
    return current/(degree+1)


def solve(matrix, rhs):
    rows = [list(row)+[v] for row,v in zip(matrix,rhs)]
    for j in range(len(rhs)):
        i = next(i for i in range(j,len(rows)) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [v/rows[j][j] for v in rows[j]]
        for i in range(len(rows)):
            if i != j:
                rows[i] = [v-rows[i][j]*w for v,w in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def upper_certificate():
    nodes = [Q(-1), Q(-737,1000), Q(-732,1000), Q(134,1000), Q(141,1000)]
    degrees = [0,1,2,3,6]
    weights = solve([[normalized_u(t,k) for t in nodes] for k in degrees],
                    [45,-5,-5,-5,-5])
    require(all(w>0 for w in weights) and sum(weights)==45, "mass")
    for k in range(1,21):
        require(5+sum(w*normalized_u(t,k) for t,w in zip(nodes,weights))>=0,"moment")
    # At the four interior nodes sqrt(1-t^2)>1/2, hence |U_k(t)|<2.
    # At -1 the normalized polynomial takes the value (-1)^k.
    require(all(1-t*t>Q(1,4) for t in nodes[1:]),"tail nodes")
    require(5-weights[0]-2*sum(weights[1:])/22>0,"tail moments")
    value = sum(w*((2+2*t)**3+ALPHA*(2+2*t)**17) for t,w in zip(nodes,weights))
    require(value<Q(382675,1000),"dual upper bound")
    return value


def positive_bernstein(coeffs, depth=0):
    if min(coeffs)>=0:
        return 1
    require(depth<25,"failed Bernstein certificate")
    left, right = [], []
    while coeffs:
        left.append(coeffs[0])
        right.append(coeffs[-1])
        coeffs = [(a+b)/2 for a,b in zip(coeffs,coeffs[1:])]
    return positive_bernstein(left,depth+1)+positive_bernstein(right[::-1],depth+1)


def lower_certificate():
    coeff = list(map(Q, ["14.43336912","29.26655907","19.40949731","4.63341550",
                         "0","0","0.05700814"]))
    # Work in s=(t+1)/2. Subtract sum c_k U_k(2s-1)/(k+1) from F(2s-1).
    residual = [Q(0)]*(DEGREE+1)
    residual[3], residual[17] = Q(4**3), ALPHA*4**17
    last, current = [], [Q(1)]
    for k,c in enumerate(coeff):
        for j,v in enumerate(current):
            residual[j] -= c*v/(k+1)
        nxt = [Q(0)]*(len(current)+1)
        for j,v in enumerate(current):
            nxt[j] -= 2*v
            nxt[j+1] += 4*v
        for j,v in enumerate(last):
            nxt[j] -= v
        last,current = current,nxt
    bernstein = [sum(residual[j]*Q(comb(i,j),comb(DEGREE,j)) for j in range(i+1))
                 for i in range(DEGREE+1)]
    pieces = positive_bernstein(bernstein)
    bound = 45*coeff[0]-5*sum(coeff[1:])
    require(all(c>=0 for c in coeff[1:]) and bound>Q(382669,1000),"lower bound")
    return bound,pieces


if __name__ == '__main__':
    lower,pieces = lower_certificate()
    print("Universal lower bound:",lower,"; verified Bernstein intervals:",pieces)
    upper = upper_certificate()
    print("Upper limit for standard two-point LP bounds:",upper,"~",float(upper))
