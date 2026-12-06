"""Exact positivity certificate for the four-player successful-hit bound.

Standard library only. Variables are (t,z,w,c), with t>0, z,w>=0,
0<=c<=1. Set u=t+z, v=t+u+t*u, d=c+w. The polynomial checked is

 N = u(t+d)(v+d)(t+c)(v+c)
     + d^2(u+d)(t+c)(v+c)
     - vc(u+d)(t+d)(v+d).

Dividing by the positive common denominator proves
 u/(u+d) + d^2/((t+d)(v+d)) > vc/((t+c)(v+c)).

The proof expands N as a polynomial in t,z,w whose coefficients are
univariate polynomials in c. Every coefficient has nonnegative degree-five
Bernstein coefficients on [0,1]. The coefficient of t^7 is exactly one,
so N is strictly positive for t>0.
"""

from collections import defaultdict
from fractions import Fraction
from math import comb

ZERO = (0, 0, 0, 0)
ONE = {ZERO: 1}


def add(*polynomials):
    result = defaultdict(int)
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            result[powers] += coefficient
    return {powers: coefficient for powers, coefficient in result.items() if coefficient}


def neg(polynomial):
    return {powers: -coefficient for powers, coefficient in polynomial.items()}


def mul(*polynomials):
    result = ONE
    for polynomial in polynomials:
        product = defaultdict(int)
        for first, left in result.items():
            for second, right in polynomial.items():
                product[tuple(x + y for x, y in zip(first, second))] += left * right
        result = {powers: coefficient for powers, coefficient in product.items() if coefficient}
    return result


def variable(index):
    powers = [0] * 4
    powers[index] = 1
    return {tuple(powers): 1}


def _certificate():
    t, z, w, c = map(variable, range(4))
    u = add(t, z)
    v = add(t, u, mul(t, u))
    d = add(c, w)
    tc, vc = add(t, c), add(v, c)
    td, vd, ud = add(t, d), add(v, d), add(u, d)
    numerator = add(
        mul(u, td, vd, tc, vc),
        mul(d, d, ud, tc, vc),
        neg(mul(v, c, ud, td, vd)),
    )
    groups = defaultdict(dict)
    for (it, iz, iw, ic), coefficient in numerator.items():
        groups[it, iz, iw][ic] = coefficient
    if groups[7, 0, 0] != {0: 1}:
        raise ArithmeticError("The strictly positive t^7 term was not certified.")
    degree = 5
    bernstein = {}
    for powers, coefficients in groups.items():
        if max(coefficients) > degree:
            raise ArithmeticError("The Bernstein degree is too small.")
        values = tuple(
            sum(Fraction(value * comb(k, exponent), comb(degree, exponent))
                for exponent, value in coefficients.items() if exponent <= k)
            for k in range(degree + 1)
        )
        if any(value < 0 for value in values):
            raise ArithmeticError(f"Negative Bernstein coefficient: {powers}, {values}")
        # Reconstruct the power basis independently to certify the convention.
        for exponent in range(degree + 1):
            reconstructed = sum(values[k] * comb(degree, k)
                                * comb(degree - k, exponent - k)
                                * (-1) ** (exponent - k)
                                for k in range(exponent + 1))
            if reconstructed != coefficients.get(exponent, 0):
                raise ArithmeticError("Bernstein reconstruction failed.")
        bernstein[powers] = values
    return numerator, bernstein


def verify_certificate():
    """Verify the complete exact certificate and return a small audit record."""
    numerator, bernstein = _certificate()
    return {
        "power_basis_terms": len(numerator),
        "coefficient_polynomials": len(bernstein),
        "bernstein_degree": 5,
        "bernstein_coefficients": sum(len(row) for row in bernstein.values()),
        "all_coefficients_nonnegative": True,
        "strict_positive_term": "t^7",
        "strict_term_coefficient": 1,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_certificate(), indent=2))

