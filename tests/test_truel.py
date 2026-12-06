"""Exact checks supporting the analytic stationary truel classification.

Finite grids test the implementation; they do not replace the proof for all
real accuracies or the proof justifying complete stationary deviations.
"""

import itertools
import unittest
from fractions import Fraction as F

import truel


def solve(matrix, rhs):
    n = len(matrix)
    rows = [[F(x) for x in matrix[i] + rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        denominator = rows[col][col]
        rows[col] = [x / denominator for x in rows[col]]
        for i in range(n):
            if i != col:
                coefficient = rows[i][col]
                rows[i] = [x - coefficient * y for x, y in zip(rows[i], rows[col])]
    return tuple(tuple(row[n:]) for row in rows)


def duel_values(p, i, j):
    """Independent linear-system solution, including the eliminated coordinate."""
    rhs = [[p[i] if winner == i else F(0) for winner in range(3)],
           [p[j] if winner == j else F(0) for winner in range(3)]]
    rows = solve([[1, -(1-p[i])], [-(1-p[j]), 1]], rhs)
    return {i: rows[0], j: rows[1]}


def independent_values(p, profile, order):
    """Solve turn-state recurrences rather than the production exit-cycle sum."""
    successor = {order[i]: order[(i+1) % 3] for i in range(3)}
    matrix = [[F(i == j) for j in range(3)] for i in range(3)]
    rhs = [[F(0)] * 3 for _ in range(3)]
    any_shooting = False
    for shooter, strategy in enumerate(profile):
        distribution = strategy if isinstance(strategy, dict) else {strategy: F(1)}
        hit_total = F(0)
        for target, probability in distribution.items():
            if target is None:
                continue
            hit = p[shooter] * probability
            any_shooting |= hit > 0
            hit_total += hit
            survivor = next(i for i in range(3) if i not in (shooter, target))
            continuation = duel_values(p, shooter, survivor)[survivor]
            rhs[shooter] = [x + hit * y for x, y in zip(rhs[shooter], continuation)]
        matrix[shooter][successor[shooter]] -= 1-hit_total
    return solve(matrix, rhs) if any_shooting else ((F(0),)*3,)*3


def local_certificate(p, profile, order):
    """Here actual nonnegative values and zero infinite-play payoff justify this check."""
    values = independent_values(p, profile, order)
    for offset, shooter in enumerate(order):
        next_player = order[(offset+1) % 3]
        passing = values[next_player][shooter]
        if passing > values[shooter][shooter]:
            return False
        for target in range(3):
            if target == shooter:
                continue
            survivor = next(i for i in range(3) if i not in (shooter, target))
            hit = duel_values(p, shooter, survivor)[survivor][shooter]
            shooting = p[shooter]*hit + (1-p[shooter])*passing
            if shooting > values[shooter][shooter]:
                return False
    return True


class TruelCertificate(unittest.TestCase):
    def test_cycle_evaluation_against_independent_recurrences(self):
        cases = [(F(3,10), F(1), F(1,2)), (F(1,5), F(2,5), F(4,5)),
                 (F(1,3),)*3, (F(1),)*3]
        profiles = list(truel.PURE_PROFILES) + [
            ({None: F(1,2), 2: F(1,2)}, {0: F(1,3), 2: F(2,3)}, 1),
            ({1: F(1,2), 2: F(1,2)}, None, {None: F(1,3), 0: F(2,3)})]
        for p, order, profile in itertools.product(cases, ((0,1,2), (0,2,1)), profiles):
            with self.subTest(p=p, order=order, profile=profile):
                actual = truel.evaluate(p, profile, order)
                self.assertEqual(actual, independent_values(p, profile, order))
                for row in actual:
                    self.assertTrue(all(0 <= x <= 1 for x in row))
                    self.assertEqual(sum(row), F(profile != (None,None,None)))

    def test_closed_classification_all_rankings_and_orders(self):
        grid = (F(1,5), F(2,5), F(3,5), F(1))
        for sorted_p in itertools.combinations(grid, 3):
            for p, order in itertools.product(itertools.permutations(sorted_p),
                                              itertools.permutations(range(3))):
                classification = truel.distinct_classification(p, order)
                with self.subTest(p=p, order=order):
                    self.assertEqual(set(truel.pure_equilibria(p, order)),
                                     set(classification.pure_profiles))

    def test_complete_deviations_agree_with_local_certificate(self):
        cases = [(F(3,10), F(1), F(1,2)), (F(1,10), F(1,5), F(1)),
                 (F(1,4), F(1,3), F(1)), (F(1,3), F(1), F(2,5)),
                 (F(1,10),)*3, (F(1),)*3]
        for p, order, profile in itertools.product(cases, ((0,1,2), (0,2,1)),
                                                   truel.PURE_PROFILES):
            with self.subTest(p=p, order=order, profile=profile):
                self.assertEqual(truel.is_equilibrium(p, profile, order),
                                 local_certificate(p, profile, order))

    def test_mosteller_and_weakest_shooting_examples(self):
        p = (F(3,10), F(1), F(1,2))
        self.assertEqual(truel.pure_equilibria(p), ((None,2,1),))
        self.assertEqual(truel.evaluate(p, (None,2,1)), (
            (F(3,10), F(7,10), F(0)), (F(3,10), F(7,10), F(0)),
            (F(99,260), F(91,260), F(7,26))))
        p = (F(1,10), F(1,5), F(1))
        self.assertEqual(truel.pure_equilibria(p), ((2,2,1),))
        self.assertEqual(truel.distinct_classification(p).weak_action, "shoot")
        self.assertFalse(truel.is_equilibrium(p, (None,2,1)))

    def test_indifference_mixed_continua_in_both_orientations(self):
        cases = [(F(1,4), F(1,3), F(1)), (F(1,3), F(1), F(2,5))]
        for p in cases:
            classification = truel.distinct_classification(p)
            self.assertEqual(classification.weak_action, "indifferent")
            self.assertEqual(classification.shoot_value, F(1,3))
            self.assertEqual(classification.wait_value, F(1,3))
            self.assertEqual(set(classification.pure_profiles), set(truel.pure_equilibria(p)))
            for probability in (F(0), F(1,4), F(2,3), F(1)):
                profile = classification.profile(probability)
                self.assertTrue(truel.is_equilibrium(p, profile))
                self.assertEqual(truel.evaluate(p, profile)[0][0], F(1,3))

    def test_ties_perfect_accuracy_and_nontermination(self):
        self.assertEqual(len(truel.pure_equilibria((F(1,10),)*3)), 5)
        self.assertEqual(len(truel.pure_equilibria((F(1),)*3)), 11)
        for p in itertools.product((F(1,5), F(3,5), F(1)), repeat=3):
            self.assertEqual(truel.evaluate(p, (None,None,None)), ((F(0),)*3,)*3)
            self.assertEqual(truel.is_equilibrium(p, (None,None,None)), p == (F(1),)*3)

    def test_rotation_and_input_contract(self):
        p, profile = (F(3,10), F(1), F(1,2)), (None,2,1)
        self.assertEqual(truel.evaluate(p, profile, "ABC"), truel.evaluate(p, profile, "BCA"))
        self.assertEqual(truel.evaluate(p, profile, "ABC"), truel.evaluate(p, profile, "CAB"))
        self.assertEqual(truel.evaluate(("0.3", "1", "1/2"), ("pass", "C", "B")),
                         truel.evaluate(p, profile))
        for invalid_p in ((0,1,1), (1,1,2), (1,1), (-1,1,1)):
            with self.assertRaises(ValueError):
                truel.evaluate(invalid_p, profile)
        for invalid_profile in ((0,2,1), ({None: F(1,2)},2,1), ({None: -1,2: 2},2,1)):
            with self.assertRaises(ValueError):
                truel.evaluate(p, invalid_profile)
        with self.assertRaises(ValueError):
            truel.evaluate(p, profile, "AAC")
        with self.assertRaises(ValueError):
            truel.distinct_classification((F(1,2),)*3)


if __name__ == "__main__":
    unittest.main()
