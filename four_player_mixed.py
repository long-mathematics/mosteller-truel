"""Exact mixed four-player equilibria for fixed rational lower continuations.

This optional module uses SymPy. The standard-library-only four_player module
supplies the game and its first-hit-flow polyhedra. This module projects their
single parameter Q exactly, retaining isolated algebraic points, intervals,
and every vertex of each polyhedral fiber.

Each returned cell includes one P/F/I status vector. Cells can overlap: they
are an exhaustive representation, not a count of distinct equilibria.
Within a cell, every convex combination of its flow vertices gives an
equilibrium after the nonlinear flow-to-strategy conversion.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cmp_to_key, lru_cache
from itertools import combinations, product

try:
    import sympy as sp
except ImportError as exc:  # pragma: no cover - environment-dependent message
    raise ImportError("four_player_mixed requires the optional SymPy package.") from exc

import four_player
from sympy.polys.matrices import DomainMatrix

Q = sp.Symbol("Q", real=True)
_root_intervals = {}


@lru_cache(maxsize=None)
def _field(root):
    return sp.QQ.algebraic_field(root)


def _interval(root, refine=False):
    if root not in _root_intervals:
        _root_intervals[root] = root.poly.intervals()[root.index][0]
    if refine:
        _root_intervals[root] = root.poly.refine_root(*_root_intervals[root], steps=8)
    return _root_intervals[root]


def _field_sign(value, domain, root):
    """Certify a real algebraic sign by exact rational interval refinement."""
    if value == domain.zero:
        return 0
    if domain == sp.QQ:
        return 1 if value > 0 else -1
    coefficients = tuple(_rational(coefficient) for coefficient in value.to_list())
    while True:
        lower, upper = _interval(root)
        left = right = sp.S.Zero
        for coefficient in coefficients:
            products = (left * lower, left * upper, right * lower, right * upper)
            left, right = min(products) + coefficient, max(products) + coefficient
        if left > 0:
            return 1
        if right < 0:
            return -1
        # The reduced field element is nonzero, so refinement terminates.
        _interval(root, refine=True)


def _compare_values(left, right):
    if left == right:
        return 0
    roots = (sp.polys.rootoftools.ComplexRootOf,)
    if all(value.is_Rational or isinstance(value, roots) for value in (left, right)):
        while True:
            a, b = _interval(left) if isinstance(left, roots) else (left, left)
            c, d = _interval(right) if isinstance(right, roots) else (right, right)
            if b <= c:
                return -1
            if d <= a:
                return 1
            if isinstance(left, roots):
                _interval(left, refine=True)
            if isinstance(right, roots):
                _interval(right, refine=True)
    return _sign(left - right)


def _rational(value):
    if isinstance(value, (str, float, sp.Float)):
        return sp.Rational(str(value))
    if hasattr(value, "numerator") and hasattr(value, "denominator"):
        return sp.Rational(value.numerator, value.denominator)
    return sp.sympify(value)


def _zero(value):
    value = sp.cancel(value)
    if value == 0 or value.is_zero is True:
        return True
    if value.is_zero is False:
        return False
    if not value.free_symbols:
        roots = value.atoms(sp.polys.rootoftools.ComplexRootOf)
        if len(roots) == 1:
            root = next(iter(roots))
            domain = _field(root)
            return domain.from_sympy(value) == domain.zero
        # Algebraic-number reduction handles identities at RootOf values.
        return all(coefficient == 0 for coefficient in sp.to_number_field(value).coeffs())
    return False


def _sign(value):
    value = sp.cancel(value)
    if _zero(value):
        return 0
    if value.is_positive is True:
        return 1
    if value.is_negative is True:
        return -1
    roots = value.atoms(sp.polys.rootoftools.ComplexRootOf)
    if len(roots) == 1:
        root = next(iter(roots))
        domain = _field(root)
        return _field_sign(domain.from_sympy(value), domain, root)
    result = sp.sign(value)
    if result in (-1, 1):
        return int(result)
    # All values used here are real algebraic. Never use a floating tolerance.
    reduced = sp.to_number_field(value).to_root(radicals=False)
    if reduced.is_positive is True:
        return 1
    if reduced.is_negative is True:
        return -1
    raise ArithmeticError(f"Could not certify the sign of the algebraic value {value}.")


def _rank(matrix):
    return len(matrix.rref(iszerofunc=_zero, simplify=sp.cancel)[1])


def _independent_rows(matrix):
    return tuple(matrix.T.rref(iszerofunc=_zero, simplify=sp.cancel)[1])


def _polynomial(value):
    numerator = sp.cancel(value).as_numer_denom()[0]
    if numerator == 0:
        return None
    polynomial = sp.Poly(numerator, Q, domain=sp.QQ)
    return polynomial.sqf_part().monic() if polynomial.degree() else None


def _ordered_unique(values):
    result = []
    for value in sorted(values, key=cmp_to_key(_compare_values)):
        if not result or _compare_values(value, result[-1]):
            result.append(value)
    return tuple(result)


def _roots(polynomials, minimum):
    result = []
    for polynomial in set(polynomials):
        if polynomial is not None:
            for root in polynomial.real_roots(radicals=False):
                if _compare_values(root, minimum) >= 0 and _compare_values(root, sp.S.One) < 0:
                    result.append(root)
    return _ordered_unique(result)


def _between(lower, upper):
    """Choose an exact rational strictly between two real algebraic numbers."""
    denominator = 2
    while True:
        numerator = int(sp.floor(lower * denominator)) + 1
        value = sp.Rational(numerator, denominator)
        if _sign(upper - value) > 0:
            return value
        denominator *= 2


def _matrices(template):
    equalities, eq_bounds, inequalities, ineq_bounds = [], [], [], []
    for constraint in template.constraints:
        row = [_rational(a) + _rational(b) * Q for a, b in constraint.coefficients]
        bound = _rational(constraint.bound[0]) + _rational(constraint.bound[1]) * Q
        if constraint.relation == "eq":
            equalities.append(row)
            eq_bounds.append(bound)
        elif constraint.relation == "le":
            inequalities.append(row)
            ineq_bounds.append(bound)
        else:
            raise ValueError(f"Unknown relation {constraint.relation!r}.")
    size = len(template.variables)
    e = sp.Matrix(equalities) if equalities else sp.zeros(0, size)
    b = sp.Matrix(eq_bounds) if eq_bounds else sp.zeros(0, 1)
    a = sp.Matrix(inequalities) if inequalities else sp.zeros(0, size)
    c = sp.Matrix(ineq_bounds) if ineq_bounds else sp.zeros(0, 1)
    return e, b, a, c


def _unique_vertices(vertices):
    result = []
    for vertex in vertices:
        vertex = tuple(sp.cancel(value) for value in vertex)
        if not any(all(_zero(x - y) for x, y in zip(vertex, old)) for old in result):
            result.append(vertex)
    return tuple(result)


def _vertices_at(e, b, a, c, parameter):
    """Enumerate all vertices of one exact bounded fiber."""
    domain = sp.QQ if parameter.is_Rational else _field(parameter)
    e, b, a, c = (DomainMatrix.from_Matrix(matrix.subs(Q, parameter)).convert_to(domain)
                  for matrix in (e, b, a, c))
    rank = len(e.rref()[1])
    if len(e.hstack(b).rref()[1]) != rank:
        return ()
    rows = e.transpose().rref()[1]
    size = e.shape[1]
    base = e.extract(list(rows), list(range(size)))
    rhs = b.extract(rows, (0,))
    vertices = []
    for selected in combinations(range(a.shape[0]), size - rank):
        matrix = base.vstack(a.extract(selected, range(size)))
        bounds = rhs.vstack(c.extract(selected, (0,)))
        if matrix.det() == domain.zero:
            continue
        vertex = matrix.inv().matmul(bounds)
        equality_slacks = (e.matmul(vertex) - b).to_list()
        inequality_slacks = (c - a.matmul(vertex)).to_list()
        if all(row[0] == domain.zero for row in equality_slacks) and all(
            _field_sign(row[0], domain, parameter) >= 0 for row in inequality_slacks
        ):
            coordinates = tuple(row[0] for row in vertex.to_list())
            if coordinates not in vertices:
                vertices.append(coordinates)
    return tuple(tuple(domain.to_sympy(value) for value in vertex) for vertex in vertices)


@dataclass(frozen=True)
class EquilibriumCell:
    """A point or open Q interval with all of its flow-polytope vertices.

    Vertex coordinates are expressions in this module's symbol Q on an
    interval, and exact algebraic constants at a point. Arbitrary convex
    combinations describe the entire fiber.
    """

    status: tuple[str, ...]
    lower: object
    upper: object
    vertices: tuple[tuple[object, ...], ...]
    variables: tuple[tuple[int, int], ...]
    order: tuple[int, ...]
    accuracies: tuple[object, ...]

    @property
    def is_point(self):
        return _zero(self.lower - self.upper)

    def flow_vertices(self, parameter=None):
        if parameter is None:
            if not self.is_point:
                raise ValueError("Supply Q for an interval cell.")
            parameter = self.lower
        parameter = _rational(parameter)
        if self.is_point:
            if not _zero(parameter - self.lower):
                raise ValueError("Q differs from this point cell.")
        elif _sign(parameter - self.lower) <= 0 or _sign(self.upper - parameter) <= 0:
            raise ValueError("Q must lie strictly inside this interval cell.")
        return tuple(tuple(sp.cancel(value.subs(Q, parameter)) for value in vertex)
                     for vertex in self.vertices)

    def profile(self, parameter=None, weights=None):
        """Recover a strategy from a convex combination of flow vertices.

        Omitting weights selects the first vertex. This is one representative,
        not a claim that the cell contains only one equilibrium.
        """
        vertices = self.flow_vertices(parameter)
        if weights is None:
            weights = (sp.S.One,) + (sp.S.Zero,) * (len(vertices) - 1)
        weights = tuple(_rational(value) for value in weights)
        if len(weights) != len(vertices) or not _zero(sum(weights) - 1) or any(
            _sign(value) < 0 for value in weights
        ):
            raise ValueError("Provide one nonnegative convex weight per vertex, summing to one.")
        flow = tuple(sp.cancel(sum(weight * vertex[j] for weight, vertex in zip(weights, vertices)))
                     for j in range(len(self.variables)))
        masses = dict(zip(self.variables, flow))
        result = [None] * len(self.accuracies)
        prefix = sp.S.One
        for player in self.order:
            row = {target: sp.cancel(masses.get((player, target), 0)
                                    / (_rational(self.accuracies[player]) * prefix))
                   for target in range(len(self.accuracies)) if target != player}
            row[None] = sp.cancel(1 - sum(row.values()))
            result[player] = row
            prefix -= sum(mass for (shooter, _), mass in masses.items() if shooter == player)
        return tuple(result)


def project_template(template, accuracies):
    """Exactly project one fixed-rational P/F/I flow template onto Q.

    Nonempty point and open-interval cells contain all their exact vertices.
    The enumeration is finite, including rank-drop fibers. Target ties can
    make active-basis enumeration expensive; no support is silently omitted.
    """
    e, b, a, c = _matrices(template)
    minimum = _rational(template.minimum_Q)
    size = len(template.variables)
    rank = _rank(e)
    augmented = e.row_join(b)
    augmented_rank = _rank(augmented)

    def cell(lower, upper, vertices):
        return EquilibriumCell(template.status, lower, upper, vertices,
                               template.variables, template.order, tuple(accuracies))

    if augmented_rank > rank:
        # A nonzero (rank+1)-minor must vanish at every feasible parameter.
        columns = augmented.rref(iszerofunc=_zero, simplify=sp.cancel)[1]
        submatrix = augmented.extract(range(augmented.rows), columns)
        rows = _independent_rows(submatrix)
        obstruction = _polynomial(augmented.extract(rows, columns).det(method="domain-ge"))
        result = []
        for parameter in _roots((obstruction,), minimum):
            vertices = _vertices_at(e, b, a, c, parameter)
            if vertices:
                result.append(cell(parameter, parameter, vertices))
        return tuple(result)

    rows = _independent_rows(e)
    base = e.extract(rows, range(size))
    rhs = b.extract(rows, (0,))
    polynomials = []
    if rank:
        columns = base.rref(iszerofunc=_zero, simplify=sp.cancel)[1]
        polynomials.append(_polynomial(base.extract(range(rank), columns).det(method="domain-ge")))
    candidate_vertices = []
    for selected in combinations(range(a.rows), size - rank):
        matrix = base.col_join(a.extract(selected, range(size)))
        bounds = rhs.col_join(c.extract(selected, (0,)))
        determinant = sp.cancel(matrix.det(method="domain-ge"))
        if determinant == 0:
            continue
        polynomials.append(_polynomial(determinant))
        vertex = tuple(sp.cancel(value) for value in matrix.inv(method="DM") * bounds)
        candidate_vertices.append(vertex)
        for value in c - a * sp.Matrix(vertex):
            polynomials.append(_polynomial(value))
    candidate_vertices = _unique_vertices(candidate_vertices)
    boundaries = _ordered_unique((minimum,) + _roots(polynomials, minimum) + (sp.S.One,))
    result = []
    for parameter in boundaries[:-1]:
        vertices = _vertices_at(e, b, a, c, parameter)
        if vertices:
            result.append(cell(parameter, parameter, vertices))
    for lower, upper in zip(boundaries, boundaries[1:]):
        sample = _between(lower, upper)
        vertices = []
        for vertex in candidate_vertices:
            candidate = sp.Matrix(vertex)
            if all(_sign(value.subs(Q, sample)) >= 0 for value in c - a * candidate):
                vertices.append(vertex)
        if vertices:
            result.append(cell(lower, upper, tuple(vertices)))
    return tuple(result)


def equilibrium_cells(game, statuses=None):
    """Return every stationary mixed equilibrium for the selected lower game.

    A game must contain fixed rational lower-continuation selectors. At a
    three-player indifference boundary, varying those selectors gives the
    remaining lower-continuation families described in the mathematical note.
    If statuses is omitted all 81 closed P/F/I systems are projected.
    """
    if statuses is None:
        statuses = product("PFI", repeat=4)
    elif isinstance(statuses, str):
        statuses = (statuses,)
    result = []
    for status in statuses:
        template = four_player.flow_template(game, status)
        result.extend(project_template(template, game.p))
    return tuple(result)
