"""Exact projection tests; skipped when the optional SymPy dependency is absent."""

from fractions import Fraction as F
from types import SimpleNamespace
import unittest

import four_player

try:
    import sympy as sp
    import four_player_mixed as mixed
except ImportError:
    sp = mixed = None


def rational_profile(profile):
    return tuple({target: F(int(value.p), int(value.q)) for target, value in row.items()}
                 for row in profile)


def projection_template(size, rows):
    """A small independent bounded linear system for the projection kernel."""
    constraints = tuple(four_player.ParametricConstraint(
        tuple((F(a), F(b)) for a, b in coefficients),
        (F(bound[0]), F(bound[1])), relation, f"row {i}")
        for i, (coefficients, bound, relation) in enumerate(rows))
    return SimpleNamespace(order=(0, 1, 2, 3),
                           variables=tuple((0, i + 1) for i in range(size)),
                           status=("I",) * 4, minimum_Q=F(0), constraints=constraints)


@unittest.skipIf(sp is None, "SymPy is an optional dependency.")
class MixedProjectionTests(unittest.TestCase):
    def test_all_supports_find_two_pure_and_one_mixed(self):
        game = four_player.build_game(("4/5", "3/4", "7/10", "9/10"))
        cells = mixed.equilibrium_cells(game)
        self.assertEqual(len(cells), 3)
        self.assertTrue(all(cell.is_point and len(cell.vertices) == 1 for cell in cells))
        self.assertEqual({cell.lower for cell in cells},
                         {sp.Rational(3, 40), sp.Rational(3, 2000), sp.Rational(118, 4997)})
        for cell in cells:
            profile = rational_profile(cell.profile())
            self.assertTrue(four_player.is_equilibrium(game, profile))
            self.assertTrue(four_player.is_equilibrium_by_complete_deviations(game, profile))
        interior = next(cell for cell in cells if cell.lower == sp.Rational(118, 4997))
        profile = interior.profile()
        self.assertEqual(profile[0][3], sp.Rational(15185, 19988))
        self.assertEqual(profile[3][0], sp.Rational(290, 1323))

    def test_target_tie_retains_entire_flow_segment(self):
        game = four_player.build_game(("2/5", "9/10", "1/5", "1/4"))
        cells = mixed.equilibrium_cells(game, statuses=("FFFF",))
        self.assertEqual(len(cells), 1)
        cell = cells[0]
        self.assertEqual(cell.lower, sp.Rational(9, 250))
        self.assertEqual(len(cell.vertices), 2)
        for weight in (sp.Rational(0), sp.Rational(1, 3), sp.Rational(1)):
            profile = rational_profile(cell.profile(weights=(weight, 1 - weight)))
            self.assertTrue(four_player.is_equilibrium(game, profile))
            self.assertEqual(profile[1][0] + profile[1][3], 1)
        with self.assertRaises(ValueError):
            cell.profile(weights=(1, 1))

    def test_perfect_last_player_zero_cycle_probability(self):
        game = four_player.build_game(("1/4", "1/2", "3/4", "1"))
        cells = mixed.equilibrium_cells(game, statuses=("FFFF",))
        self.assertEqual(len(cells), 1)
        self.assertEqual(cells[0].lower, 0)
        profile = rational_profile(cells[0].profile())
        self.assertEqual(tuple(next(target for target, mass in row.items() if mass == 1)
                               for row in profile), (3, 0, 3, 2))
        self.assertTrue(four_player.is_equilibrium(game, profile))

    def test_open_parameter_interval_and_endpoint(self):
        # u=1-Q and 0<=u<=1/2 gives exactly Q in [1/2,1).
        template = projection_template(1, [
            ([(1, 0)], (1, -1), "eq"),
            ([(-1, 0)], (0, 0), "le"),
            ([(1, 0)], (F(1, 2), 0), "le"),
        ])
        cells = mixed.project_template(template, (1,) * 4)
        points = [cell for cell in cells if cell.is_point]
        intervals = [cell for cell in cells if not cell.is_point]
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0].lower, sp.Rational(1, 2))
        self.assertEqual(len(intervals), 1)
        self.assertEqual((intervals[0].lower, intervals[0].upper), (sp.Rational(1, 2), 1))
        self.assertEqual(intervals[0].flow_vertices(F(3, 4)), ((sp.Rational(1, 4),),))
        with self.assertRaises(ValueError):
            intervals[0].flow_vertices()
        with self.assertRaises(ValueError):
            intervals[0].flow_vertices(1)

    def test_rank_drop_retains_extra_critical_fiber_vertices(self):
        # Away from Q=1/2, x=0 and y=1-Q. At Q=1/2 the fiber is a segment.
        template = projection_template(2, [
            ([(1, 0), (1, 0)], (1, -1), "eq"),
            ([(F(-1, 2), 1), (0, 0)], (0, 0), "eq"),
            ([(-1, 0), (0, 0)], (0, 0), "le"),
            ([(0, 0), (-1, 0)], (0, 0), "le"),
        ])
        cells = mixed.project_template(template, (1,) * 4)
        critical = next(cell for cell in cells
                        if cell.is_point and cell.lower == sp.Rational(1, 2))
        self.assertEqual(set(critical.vertices),
                         {(sp.Rational(1, 2), 0), (0, sp.Rational(1, 2))})
        self.assertEqual(len([cell for cell in cells if not cell.is_point]), 2)

    def test_irrational_parameter_points_are_certified_exactly(self):
        # u=1-Q and Q*u=1/8 give the two roots of 8Q^2-8Q+1.
        template = projection_template(1, [
            ([(1, 0)], (1, -1), "eq"),
            ([(0, 1)], (F(1, 8), 0), "eq"),
            ([(-1, 0)], (0, 0), "le"),
            ([(1, 0)], (1, 0), "le"),
        ])
        cells = mixed.project_template(template, (1,) * 4)
        self.assertEqual(len(cells), 2)
        for cell in cells:
            self.assertTrue(cell.is_point)
            parameter = cell.lower
            self.assertTrue(mixed._zero(8 * parameter**2 - 8 * parameter + 1))
            self.assertTrue(mixed._zero(cell.vertices[0][0] - (1 - parameter)))
            self.assertGreater(mixed._sign(cell.vertices[0][0]), 0)


if __name__ == "__main__":
    unittest.main()
