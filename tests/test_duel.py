"""Exact finite-state certificates for the alternating sole-survivor duel.

These checks support the analytic proof; the finite grids do not themselves
prove the assertions for all real parameters or all behavioral deviations.
"""

import itertools
import unittest
from fractions import Fraction as F


def transition(p, q, x=F(1), y=F(1)):
    """States: A to move, B to move, A wins, B wins."""
    a, b = p * x, q * y
    return [[F(0), 1 - a, a, F(0)],
            [1 - b, F(0), F(0), b],
            [F(0), F(0), F(1), F(0)],
            [F(0), F(0), F(0), F(1)]]


def solve(matrix, rhs):
    """Gauss-Jordan elimination, independently of the duel's closed form."""
    n = len(matrix)
    rows = [[F(v) for v in matrix[i] + rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [v / scale for v in rows[col]]
        for i in range(n):
            if i != col:
                scale = rows[i][col]
                rows[i] = [v - scale * w for v, w in zip(rows[i], rows[col])]
    return [row[n:] for row in rows]


def evaluate(p, q, x=F(1), y=F(1)):
    """Return (A win, B win, expected turns) from both decision states."""
    chain = transition(p, q, x, y)
    if chain[0][2] == chain[1][3] == 0:
        # The two turn states form a closed class: nobody wins, duration infinite.
        return [(F(0), F(0), None), (F(0), F(0), None)]
    matrix = [[F(i == j) - chain[i][j] for j in range(2)] for i in range(2)]
    rhs = [chain[i][2:] + [F(1)] for i in range(2)]
    return [tuple(row) for row in solve(matrix, rhs)]


def resists_stationary_deviations(p, q, x, y, starts=(0, 1)):
    """Check complete stationary deviations on the documented firing grid."""
    values = evaluate(p, q, x, y)
    for firing in (F(0), F(1, 4), F(2, 3), F(1)):
        a_deviation = evaluate(p, q, firing, y)
        b_deviation = evaluate(p, q, x, firing)
        if any(a_deviation[s][0] > values[s][0] or
               b_deviation[s][1] > values[s][1] for s in starts):
            return False
    return True


class DuelCertificate(unittest.TestCase):
    accuracies = (F(0), F(1, 3), F(2, 5), F(1))
    firing = (F(0), F(1, 4), F(2, 3), F(1))

    def test_closed_forms_against_independent_chain_solver(self):
        for p, q, x, y in itertools.product(self.accuracies, self.accuracies,
                                           self.firing, self.firing):
            a, b = p * x, q * y
            d = a + b - a * b
            actual = evaluate(p, q, x, y)
            with self.subTest(p=p, q=q, x=x, y=y):
                if d == 0:
                    self.assertEqual(actual, [(F(0), F(0), None)] * 2)
                else:
                    self.assertEqual(actual, [
                        (a / d, (1 - a) * b / d, (2 - a) / d),
                        ((1 - b) * a / d, b / d, (2 - b) / d)])
                    for a_win, b_win, duration in actual:
                        self.assertEqual(a_win + b_win, 1)
                        self.assertGreaterEqual(duration, 1)

    def test_stationary_equilibrium_classification_on_grid(self):
        for p, q, x, y in itertools.product(self.accuracies, self.accuracies,
                                           self.firing, self.firing):
            if p > 0 and q > 0:
                expected = x == y == 1
            elif p > 0:
                expected = x > 0
            elif q > 0:
                expected = y > 0
            else:
                expected = True
            with self.subTest(p=p, q=q, x=x, y=y):
                self.assertEqual(resists_stationary_deviations(p, q, x, y), expected)

    def test_perfect_first_shot_initial_nash_is_not_markov_perfect(self):
        p, q, x, y = F(1), F(1, 2), F(1), F(0)
        self.assertTrue(resists_stationary_deviations(p, q, x, y, starts=(0,)))
        self.assertFalse(resists_stationary_deviations(p, q, x, y))
        self.assertEqual(evaluate(p, q, x, F(1))[1][1], q)

    def test_strict_shooting_gap_and_first_mover_advantage(self):
        for p, q in itertools.product(self.accuracies[1:], repeat=2):
            a_turn, b_turn = evaluate(p, q)
            gap = p * q / (p + q - p * q)
            self.assertGreater(gap, 0)
            self.assertEqual(p + (1 - p) * b_turn[0], a_turn[0])
            self.assertEqual(q + (1 - q) * a_turn[1], b_turn[1])
            self.assertEqual(a_turn[0] - b_turn[0], gap)
            self.assertEqual(b_turn[1] - a_turn[1], gap)

    def test_absorption_distribution_by_forward_propagation(self):
        for p, q in itertools.product(self.accuracies[1:], repeat=2):
            chain = transition(p, q)
            mass = [F(1), F(0), F(0), F(0)]
            r = (1 - p) * (1 - q)
            for turn in range(1, 17):
                following = [sum(mass[i] * chain[i][j] for i in range(4))
                             for j in range(4)]
                k = (turn - 1) // 2
                expected = (r ** k * p, F(0)) if turn % 2 else (
                    F(0), r ** k * (1 - p) * q)
                self.assertEqual(tuple(following[j] - mass[j] for j in (2, 3)), expected)
                self.assertEqual(sum(following), 1)
                if turn % 2 == 0:
                    self.assertEqual(sum(following[:2]), r ** (turn // 2))
                mass = following

    def test_mosteller_duel_continuations(self):
        cases = [
            (F(3, 10), F(1), ((F(3, 10), F(7, 10)), (F(0), F(1)))),
            (F(3, 10), F(1, 2), ((F(6, 13), F(7, 13)), (F(3, 13), F(10, 13)))),
            (F(1), F(1, 2), ((F(1), F(0)), (F(1, 2), F(1, 2))))]
        for p, q, expected in cases:
            self.assertEqual(tuple(row[:2] for row in evaluate(p, q)), expected)


if __name__ == "__main__":
    unittest.main()
