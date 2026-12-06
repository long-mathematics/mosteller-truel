"""Exact checks of coexistence utilities and the survival-only classification."""

import contextlib
from fractions import Fraction as F
import io
from itertools import product
import unittest

import coexistence as coex
import truel


def solve(matrix, rhs):
    """Independent exact Gaussian elimination for several right-hand sides."""
    n = len(matrix)
    rows = [list(map(F, row)) + list(map(F, values)) for row, values in zip(matrix, rhs)]
    for column in range(n):
        pivot = next(row for row in range(column, n) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        factor = rows[column][column]
        rows[column] = [x / factor for x in rows[column]]
        for row in range(n):
            if row != column:
                factor = rows[row][column]
                rows[row] = [x - factor * y for x, y in zip(rows[row], rows[column])]
    return tuple(tuple(row[n:]) for row in rows)


def independent_values(p, profile, utility, peaceful, order):
    """Solve duel recurrences, then three turn-state recurrences independently."""
    profile = tuple(row if isinstance(row, dict) else {row: F(1)} for row in profile)
    if all(row.get(None, 0) == 1 for row in profile):
        return ((utility,) * 3,) * 3
    matrix, rhs = [], []
    for shooter in range(3):
        firing = sum(mass for target, mass in profile[shooter].items() if target is not None)
        row = [F(int(shooter == other)) for other in range(3)]
        following = order[(order.index(shooter) + 1) % 3]
        row[following] -= 1 - p[shooter] * firing
        reward = [F(0)] * 3
        for target, mass in profile[shooter].items():
            if target is None:
                continue
            survivor = next(i for i in range(3) if i not in (shooter, target))
            if tuple(sorted((shooter, survivor))) in peaceful:
                own, other = utility, utility
            else:
                # Two columns are each survivor's win probability; two rows
                # mean the shooter or its opponent acts next in the duel.
                duel = solve([[1, -(1 - p[shooter])], [-(1 - p[survivor]), 1]],
                             [[p[shooter], 0], [0, p[survivor]]])
                own, other = duel[1]
            reward[shooter] += p[shooter] * mass * own
            reward[survivor] += p[shooter] * mass * other
        matrix.append(row)
        rhs.append(reward)
    return solve(matrix, rhs)


def pair_selections():
    return tuple(tuple(pair for bit, pair in enumerate(coex.PAIRS) if mask & (1 << bit))
                 for mask in range(8))


class CoexistenceTests(unittest.TestCase):
    def test_baseline_compatibility(self):
        for p in ((F(3, 10), F(1), F(1, 2)), (F(1, 10), F(1, 5), F(4, 5))):
            for order in ("ABC", "ACB"):
                for profile in truel.PURE_PROFILES:
                    self.assertEqual(coex.evaluate(p, profile, order=order),
                                     truel.evaluate(p, profile, order))
                self.assertEqual(tuple(eq.profile for eq in coex.pure_equilibria(p, order=order)),
                                 truel.pure_equilibria(p, order))

    def test_independent_linear_evaluation(self):
        p = (F(1, 4), F(1, 2), F(3, 4))
        profiles = ((None, None, None), (None, 2, 1),
                    ({None: F(1, 3), 1: F(1, 3), 2: F(1, 3)},
                     {0: F(2, 3), 2: F(1, 3)}, {None: F(1, 2), 0: F(1, 2)}))
        for utility in (F(0), F(2, 3), F(1)):
            for peaceful in pair_selections():
                for order in ((0, 1, 2), (0, 2, 1)):
                    for profile in profiles:
                        self.assertEqual(coex.evaluate(p, profile, utility, peaceful, order),
                                         independent_values(p, profile, utility, peaceful, order))

    def test_mosteller_threshold(self):
        p = (F(3, 10), F(1), F(1, 2))
        fight = (None, 2, 1)
        peace = (None, None, None)
        self.assertEqual(tuple(eq.profile for eq in coex.pure_equilibria(p, F(69, 100))), (fight,))
        self.assertEqual(set(eq.profile for eq in coex.pure_equilibria(p, F(7, 10))), {fight, peace})
        self.assertEqual(coex.evaluate(p, fight, F(9, 10))[0], (F(3, 10), F(7, 10), F(0)))
        self.assertEqual(coex.evaluate(p, peace, F(7, 10)), ((F(7, 10),) * 3,) * 3)
        self.assertFalse(coex.is_equilibrium(p, peace, F(699, 1000)))
        self.assertTrue(coex.is_equilibrium(p, peace, F(7, 10)))

    def test_duel_selection_and_universal_passing(self):
        p = (F(1, 4), F(1, 2), F(3, 4))
        for peaceful in pair_selections():
            self.assertTrue(coex.is_equilibrium(p, (None,) * 3, 1, peaceful))
            self.assertEqual(coex.evaluate(p, (None,) * 3, 1, peaceful), ((F(1),) * 3,) * 3)
        self.assertFalse(coex.is_equilibrium(p, (None,) * 3, F(9, 10), "AB"))
        self.assertEqual(coex.pure_equilibria(p, F(9, 10), "AB"), ())

    def test_endpoint_pure_counts_and_boundaries(self):
        cases = (((F(1, 4), F(1, 2), F(3, 4)), 32),
                 ((F(1, 4), F(1, 2), F(1)), 35),
                 ((F(27, 167), F(1, 3), F(9, 10)), 33),
                 ((F(1, 4), F(1, 3), F(1)), 36))
        for p, count in cases:
            found = coex.pure_equilibria(p, 1)
            self.assertEqual(len(found), count)
            for eq in found:
                self.assertTrue(coex.endpoint_equilibrium_by_structure(p, eq.profile, eq.peaceful_pairs))
        p = cases[0][0]
        for peaceful in pair_selections():
            expected = {0: 2, 1: 2, 2: 4, 3: 12}[len(peaceful)]
            self.assertEqual(len(coex.pure_equilibria(p, 1, peaceful)), expected)
        # The original weakest-player indifference continuum survives at
        # utility 1 when every duel chooses mutual shooting.
        p = cases[-1][0]
        for probability in (F(0), F(2, 7), F(1)):
            profile = ({None: 1 - probability, 2: probability}, 2, 1)
            self.assertTrue(coex.is_equilibrium(p, profile, 1))
            self.assertTrue(coex.endpoint_equilibrium_by_structure(p, profile))

    def test_mixed_structural_classification_against_complete_deviations(self):
        # Half-integral distributions include pass/target mixing and mixtures
        # between targets. The structural theorem does not evaluate values.
        choices = []
        for i in range(3):
            acts = truel.ACTIONS[i]
            choices.append(tuple({acts[0]: F(a, 2), acts[1]: F(b, 2), acts[2]: F(2-a-b, 2)}
                                 for a in range(3) for b in range(3-a)))
        profiles = tuple(product(*choices))
        cases = [((F(1, 4), F(1, 2), F(3, 4)), "ABC", peaceful)
                 for peaceful in pair_selections()]
        cases += [((F(1, 4), F(1, 2), F(1)), order, peaceful)
                  for order in ("ABC", "ACB")
                  for peaceful in (((1, 2),), ((0, 2), (1, 2)), coex.PAIRS)]
        for p, order, peaceful in cases:
            for profile in profiles:
                self.assertEqual(coex.is_equilibrium(p, profile, 1, peaceful, order),
                                 coex.endpoint_equilibrium_by_structure(p, profile, peaceful, order),
                                 (p, order, peaceful, profile))

    def test_perfect_shooter_guarding(self):
        p = (F(1, 4), F(1, 2), F(1))
        examples = (("BC", (2, {None: F(1, 3), 0: F(2, 3)}, 0)),
                    ("AC,BC", (1, {None: F(1, 3), 0: F(2, 3)}, 0)),
                    ("AB,AC,BC", ({1: F(1, 3), 2: F(2, 3)},
                                  {None: F(1, 2), 0: F(1, 3), 2: F(1, 6)}, 0)))
        for peaceful, profile in examples:
            self.assertTrue(coex.is_equilibrium(p, profile, 1, peaceful, "ABC"))
            self.assertTrue(coex.endpoint_equilibrium_by_structure(p, profile, peaceful, "ABC"))
            self.assertFalse(coex.is_equilibrium(p, profile, 1, peaceful, "ACB"))
            self.assertFalse(coex.endpoint_equilibrium_by_structure(p, profile, peaceful, "ACB"))

    def test_nontermination_invalidates_local_certificate(self):
        p = (F(1),) * 3
        profile = (1, None, None)
        values = coex.evaluate(p, profile, 1)
        self.assertEqual(values[0][0], 0)
        # Any aimed one-shot deviation gives the shooter zero: the remaining
        # perfect opponent fires first in their mutually shooting duel.
        for i in range(3):
            self.assertGreaterEqual(values[i][i], 0)
            self.assertGreaterEqual(values[i][i], values[(i + 1) % 3][i])
        # A's complete deviation to passing forever instead gives utility 1.
        self.assertEqual(coex.evaluate(p, (None,) * 3, 1)[0][0], 1)
        self.assertFalse(coex.is_equilibrium(p, profile, 1))
        with self.assertRaises(ValueError):
            coex.endpoint_equilibrium_by_structure(p, profile)

    def test_validation_and_cli(self):
        p = (F(3, 10), F(1), F(1, 2))
        for utility in (F(-1, 10), F(11, 10)):
            with self.assertRaises(ValueError):
                coex.evaluate(p, (None,) * 3, utility)
        with self.assertRaises(ValueError):
            coex.evaluate(p, (None,) * 3, 1, "AA")
        with self.assertRaises(ValueError):
            coex.evaluate(p, (None,) * 3, 1, "AD")
        self.assertEqual(coex.evaluate(p, (None,) * 3, 1, ["AB", "CA"]),
                         coex.evaluate(p, (None,) * 3, 1, ((0, 1), (0, 2))))
        for utility, count in (("7/10", 2), ("1", 35)):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                coex.main(["3/10", "1", "1/2", "--coexistence", utility])
            self.assertIn(f"Pure stationary equilibria: {count}.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
