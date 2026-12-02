"""Exact rational verification of the six-point Petersen perturbation.

Run with Python 3 (standard library only):
    python scripts/verify_petersen_instability.py

The coordinates are represented in the sum-zero subspace of R^5.  The
common factor sqrt(5/6) in the Petersen points is eliminated symbolically;
all quantities entering E'(0) and E''(0) are rational.
"""
from fractions import Fraction as Q
from itertools import combinations

ALPHA = Q(4782969, 66081734537108)
EDGES = list(combinations(range(5), 2))

# Nonzero tangent vectors, with indices 0,...,4 corresponding to 1,...,5.
TANGENTS = {
    (0, 1): (0, 0, 1, -1, 0),
    (0, 2): (0, -1, 0, 1, 0),
    (0, 3): (0, 1, -1, 0, 0),
    (1, 4): (0, 0, -1, 1, 0),
    (2, 4): (0, 1, 0, -1, 0),
    (3, 4): (0, -1, 1, 0, 0),
}
ZERO = (0, 0, 0, 0, 0)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def q_vector(edge):
    """q_ab = e_a + e_b - (2/5)1; p_ab = sqrt(5/6) q_ab."""
    a, b = edge
    return tuple(Q(int(i == a) + int(i == b)) - Q(2, 5)
                 for i in range(5))


def potential_prime(s):
    z = 4 - s
    return -3 * z**2 - 17 * ALPHA * z**16


def potential_second(s):
    z = 4 - s
    return 6 * z + 272 * ALPHA * z**15


def verify():
    q = {edge: q_vector(edge) for edge in EDGES}
    u = {edge: TANGENTS.get(edge, ZERO) for edge in EDGES}

    # For p_ab = sqrt(5/6) q_ab, the initial inner products are rational.
    def p_dot(e, f):
        return Q(5, 6) * dot(q[e], q[f])

    first_derivative_coefficient = Q(0)
    second_derivative = Q(0)

    for i, e in enumerate(EDGES):
        for f in EDGES[i + 1:]:
            g = p_dot(e, f)
            s = 2 - 2 * g

            # s'(0) = -2 sqrt(5/6) A, hence s'(0)^2 = (10/3) A^2.
            A = dot(q[e], u[f]) + dot(u[e], q[f])
            first_derivative_coefficient += potential_prime(s) * A
            s_prime_squared = Q(10, 3) * A**2

            # x_e''(0) = -||u_e||^2 p_e for the unit-speed great-circle
            # parametrization x_e(t)=cos(||u_e||t)p_e+sin(||u_e||t)u_e/||u_e||.
            s_second = (2 * g * (dot(u[e], u[e]) + dot(u[f], u[f]))
                        - 4 * dot(u[e], u[f]))
            second_derivative += (potential_second(s) * s_prime_squared
                                  + potential_prime(s) * s_second)

    assert first_derivative_coefficient == 0
    expected = Q(-22861859216350, 2915370641343)
    assert second_derivative == expected

    print("E'(0) = 0")
    print("E''(0) =", second_derivative)
    print("E''(0) ~=", float(second_derivative))
    print("Strictly negative:", second_derivative < 0)


if __name__ == "__main__":
    verify()
