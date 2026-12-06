"""Exact arbitrary-utility projection and nontermination-boundary regressions."""

from fractions import Fraction as F
import unittest

import four_player
import survivor_utilities as utilities

try:
    import sympy as sp
    import survivor_utility_mixed as mixed
except ImportError:
    sp = mixed = None


def duel_stage(first, second, accuracies=("1/3", "2/3")):
    """Arguments are the players' (own-sole, other-sole, coexistence) triples."""
    w1, l1, c1 = first
    w2, l2, c2 = second
    game = utilities.build_game(accuracies, {
        "A": (w1, l2), "B": (l1, w2), "AB": (c1, c2),
    })
    return utilities.build_stage(game, "AB", {})


def four_stage(accuracies):
    """Reuse independently classified baseline continuations in the generic stage."""
    original = four_player.build_game(accuracies)
    game = utilities.build_game(accuracies, utilities.utility_table(
        4, lambda i, survivors: int(survivors == {i})))
    stage = utilities.Stage(game, frozenset(range(4)), original.order, original.exits, False)
    return original, stage


@unittest.skipIf(sp is None, "SymPy is an optional dependency.")
class GeneralUtilityMixedTests(unittest.TestCase):
    def test_opposite_strict_orders_have_no_stationary_equilibrium(self):
        stage = duel_stage((F(1, 2), 0, 1), (F(1, 2), 1, 0))
        solution = mixed.solve_stage(stage)
        self.assertEqual(solution.cells, ())
        self.assertIsNone(solution.all_pass)
        self.assertTrue(solution.lower_verified)

    def test_normalized_duel_with_player_specific_coexistence(self):
        for coexistence in ((F(1, 4), F(3, 4)), (1, 1)):
            stage = duel_stage((1, 0, coexistence[0]), (1, 0, coexistence[1]))
            solution = mixed.solve_stage(stage)
            self.assertEqual(len(solution.cells), 1)
            cell = solution.cells[0]
            self.assertTrue(cell.is_point)
            self.assertEqual(cell.lower, sp.Rational(2, 9))
            profile = cell.profile()
            self.assertEqual((profile[0][1], profile[1][0]), (1, 1))
            self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
            self.assertEqual(solution.all_pass is not None, coexistence == (1, 1))
            if solution.all_pass is not None:
                self.assertTrue(utilities.stage_is_equilibrium(stage, solution.all_pass))

    def test_invalid_vertices_can_have_valid_convex_combinations(self):
        # Every terminal payoff is 0; coexistence pays 1 to both players.
        # A sole active shooter should stop. If both fire positively, neither
        # can obtain coexistence by a unilateral deviation. At Q=3/4 the
        # closed II fiber has two sole-active vertices; both must be retained
        # because their interior convex combinations are valid equilibria.
        stage = duel_stage((0, 0, 1), (0, 0, 1), ("1/2", "1/2"))
        solution = mixed.solve_stage(stage, statuses="II")
        parameter = sp.Rational(3, 4)
        cell = next(cell for cell in solution.cells
                    if not cell.is_point and cell.lower < parameter < cell.upper)
        self.assertEqual(cell.strict_guards, (0, 1))
        self.assertEqual(set(cell.flow_vertices(parameter)),
                         {(sp.Rational(1, 4), 0), (0, sp.Rational(1, 4))})
        with self.assertRaises(ValueError):
            cell.profile(parameter, weights=(1, 0))
        with self.assertRaises(ValueError):
            cell.profile(parameter, weights=(0, 1))
        for weights in (None, (F(1, 3), F(2, 3))):
            profile = cell.profile(parameter, weights)
            self.assertGreater(profile[0][1], 0)
            self.assertGreater(profile[1][0], 0)
            self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
        # Closed one-active support families are entirely excluded.
        self.assertEqual(mixed.solve_stage(stage, statuses="IP").cells, ())

    def test_signed_utilities_allow_a_single_active_player(self):
        stage = duel_stage((0, -2, -1), (-2, -1, -3), ("1/2", "3/4"))
        solution = mixed.solve_stage(stage, statuses="IP")
        self.assertIsNone(solution.all_pass)
        cell = next(cell for cell in solution.cells if not cell.is_point)
        profile = cell.profile(sp.Rational(3, 4))
        self.assertEqual(profile[0][1], sp.Rational(1, 2))
        self.assertEqual(profile[1][None], 1)
        self.assertEqual(cell.strict_guards, ())
        self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
        self.assertEqual(utilities.evaluate_stage(stage, profile)[0], (0, -1))

    def test_survivor_subset_indices_and_rotated_perfect_shooter(self):
        game = utilities.build_game(("1/5", "1", "2/5", "1/2"),
                                    utilities.utility_table(4, lambda i, s: int(s == {i})),
                                    order="DBAC")
        stage = utilities.build_stage(game, "BD", {})
        solution = mixed.solve_stage(stage)
        self.assertEqual(solution.players, (1, 3))
        self.assertEqual(len(solution.cells), 1)
        cell = solution.cells[0]
        self.assertEqual(cell.lower, 0)
        self.assertEqual(cell.order[-1], 1)
        profile = cell.profile()
        self.assertEqual(set(profile), {1, 3})
        self.assertEqual(set(profile[1]), {None, 3})
        self.assertEqual(set(profile[3]), {None, 1})
        self.assertTrue(utilities.stage_is_equilibrium(stage, profile))

    def test_peaceful_pair_changes_the_unique_full_mixed_truel_solution(self):
        def payoff(player, survivors):
            return int(survivors == {player} or
                       (survivors == {0, 2} and player in survivors))

        game = utilities.build_game(("1/4", "1/2", "3/4"),
                                    utilities.utility_table(3, payoff))
        stage = utilities.build_stage(game, "ABC", {
            "AB": ("B", "A"), "AC": (None, None), "BC": ("C", "B"),
        })
        solution = mixed.solve_stage(stage)
        self.assertIsNone(solution.all_pass)
        self.assertEqual(len(solution.cells), 1)
        cell = solution.cells[0]
        self.assertEqual(cell.status, ("F", "F", "F"))
        self.assertTrue(cell.is_point)
        self.assertEqual(cell.lower, sp.Rational(3, 32))
        self.assertEqual(len(cell.vertices), 1)
        profile = cell.profile()
        self.assertEqual((profile[0][1], profile[1][2], profile[2][1]), (1, 1, 1))
        self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
        self.assertEqual(utilities.evaluate_stage(stage, profile)[0],
                         (F(109, 145), F(36, 145), F(17, 29)))

    def test_four_player_two_pure_and_one_mixed_are_preserved(self):
        original, stage = four_stage(("4/5", "3/4", "7/10", "9/10"))
        solution = mixed.solve_stage(stage)
        self.assertIsNone(solution.all_pass)
        self.assertFalse(solution.lower_verified)
        self.assertEqual(len(solution.cells), 3)
        self.assertEqual({cell.lower for cell in solution.cells},
                         {sp.Rational(3, 40), sp.Rational(3, 2000), sp.Rational(118, 4997)})
        for cell in solution.cells:
            profile = cell.profile()
            self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
            self.assertTrue(four_player.is_equilibrium(original, tuple(profile[i] for i in range(4))))

    def test_four_player_target_mixture_segment_is_preserved(self):
        original, stage = four_stage(("2/5", "9/10", "1/5", "1/4"))
        solution = mixed.solve_stage(stage, statuses="FFFF")
        self.assertEqual(len(solution.cells), 1)
        cell = solution.cells[0]
        self.assertEqual(cell.lower, sp.Rational(9, 250))
        self.assertEqual(len(cell.vertices), 2)
        for weights in ((1, 0), (F(1, 3), F(2, 3)), (0, 1)):
            profile = cell.profile(weights=weights)
            self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
            self.assertTrue(four_player.is_equilibrium(original, tuple(profile[i] for i in range(4))))

    def test_four_player_perfect_shooter_and_canceled_last_condition(self):
        _, stage = four_stage(("1/4", "1/2", "3/4", "1"))
        solution = mixed.solve_stage(stage, statuses="FFFF")
        self.assertEqual(len(solution.cells), 1)
        cell = solution.cells[0]
        self.assertEqual(cell.lower, 0)
        profile = cell.profile()
        self.assertEqual(tuple(next(j for j, mass in profile[i].items() if mass == 1)
                               for i in range(4)), (3, 0, 3, 2))
        self.assertTrue(utilities.stage_is_equilibrium(stage, profile))
        # At this second parameter vector, the PPFF candidate passes every
        # uncanceled-Q last-row check but the perfect shooter's permanent
        # pass deviation gains 399/10000. Its support must be rejected.
        _, bad_stage = four_stage(("1/10", "2/5", "3/10", "1"))
        self.assertFalse(utilities.stage_is_equilibrium(bad_stage, (None, None, 0, 1)))
        self.assertEqual(mixed.solve_stage(bad_stage, statuses="PPFF").cells, ())

    def test_multiple_perfect_shooters_have_an_explicit_projection_limit(self):
        stage = duel_stage((1, 0, 0), (1, 0, 0), (1, 1))
        self.assertTrue(utilities.stage_is_equilibrium(stage, (1, 0)))
        with self.assertRaisesRegex(ValueError, "at most one perfect"):
            mixed.solve_stage(stage)


if __name__ == "__main__":
    unittest.main()
