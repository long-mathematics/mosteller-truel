"""Complete rational stage classification, including all perfect boundaries."""

from fractions import Fraction as F
import unittest

import survivor_utilities as games

try:
    import sympy as sp
    import n_player_mixed_stage as mixed
    import survivor_utility_mixed as previous
except ImportError:
    sp = mixed = previous = None


def duel_stage(first, second, accuracies=(1, 1)):
    """Each argument gives (own sole, other's sole, coexistence) utilities."""
    w1, l1, c1 = first
    w2, l2, c2 = second
    game = games.build_game(accuracies, {
        "A": (w1, l2), "B": (l1, w2), "AB": (c1, c2),
    })
    return games.build_stage(game, "AB", {})


def synthetic_stage(accuracies, order=None, own=0, other=0):
    """Independent fixed continuations with one maximizing target per actor."""
    count = len(accuracies)
    game = games.build_game(accuracies, games.utility_table(count, lambda i, s: 0), order=order)
    exits = {}
    for i in range(count):
        for j in range(count):
            if i == j:
                continue
            value = [F(other)] * count
            value[i] = F(own if j == (i + 1) % count else own - 1)
            exits[i, j] = tuple(value)
    return games.Stage(game, frozenset(range(count)), game.order, exits, False)


@unittest.skipIf(sp is None, "SymPy is an optional dependency.")
class NPlayerMixedStageTests(unittest.TestCase):
    def test_two_perfect_duel_preserves_each_starting_state(self):
        stage = duel_stage((1, 0, 0), (1, 0, 0))
        solved = mixed.solve_stage(stage)
        self.assertEqual(solved.positive_cells, ())
        self.assertEqual(len(solved.zero_cells), 1)
        self.assertIsNone(solved.all_pass)
        self.assertTrue(solved.lower_verified)
        cell = solved.zero_cells[0]
        self.assertEqual(cell.full_perfect, (0, 1))
        self.assertEqual(set(cell.blocks), {(0,), (1,)})
        self.assertEqual(cell.profile(), {0: {1: 1, None: 0}, 1: {0: 1, None: 0}})
        self.assertTrue(games.stage_is_equilibrium(stage, cell.profile()))
        # B's shot is unreachable from A's starting state but is required
        # for equilibrium in the subgame with B to move.
        self.assertFalse(games.stage_is_equilibrium(stage, (1, None)))
        self.assertEqual(mixed.solve_stage(stage, statuses="FP").cells, ())

    def test_positive_cycle_and_all_indifferent_perfect_endpoints(self):
        stage = duel_stage((0, 0, 1), (0, 0, 1))
        solved = mixed.solve_stage(stage, statuses="II")
        self.assertEqual(len(solved.positive_cells), 1)
        positive = solved.positive_cells[0]
        self.assertEqual((positive.lower, positive.upper, positive.is_point), (0, 1, False))
        with self.assertRaises(ValueError):
            positive.profile(0)
        with self.assertRaises(ValueError):
            positive.profile(1)
        profile = positive.profile(sp.Rational(1, 2))
        self.assertTrue(games.stage_is_equilibrium(stage, profile))
        self.assertEqual((1 - profile[0][1]) * (1 - profile[1][0]), sp.Rational(1, 2))
        # Restricted I retains full-firing endpoints, including two full
        # perfect shooters, rather than silently requiring a literal F label.
        self.assertEqual({cell.full_perfect for cell in solved.zero_cells},
                         {(0,), (1,), (0, 1)})
        for cell in solved.zero_cells:
            self.assertTrue(games.stage_is_equilibrium(stage, cell.profile()))
        self.assertTrue(games.stage_is_equilibrium(stage, solved.all_pass))

    def test_removed_vertices_have_valid_combinations_at_zero_cycle(self):
        stage = duel_stage((0, 0, 1), (0, 0, 1))
        solved = mixed.solve_stage(stage, statuses="FI")
        cell = next(cell for cell in solved.zero_cells if cell.full_perfect == (0,))
        self.assertEqual(set(cell.vertices), {(0, 1), (1, 0)})
        for weights in ((1, 0), (0, 1)):
            with self.assertRaisesRegex(ValueError, "strict guard"):
                cell.profile(weights=weights)
        for weights in (None, (F(1, 4), F(3, 4))):
            profile = cell.profile(weights=weights)
            self.assertEqual(profile[0][1], 1)
            self.assertGreater(profile[1][0], 0)
            self.assertLess(profile[1][0], 1)
            self.assertTrue(games.stage_is_equilibrium(stage, profile))
        with self.assertRaisesRegex(ValueError, "convex weights"):
            cell.profile(weights=(1, 1))
        with self.assertRaisesRegex(ValueError, "Q=0"):
            cell.profile(1)
        # Both one-active supports violate the permanent-pass condition.
        self.assertEqual(mixed.solve_stage(stage, statuses=("FP", "PF")).cells, ())

    def test_five_player_blocks_include_partial_perfect_and_imperfect_actors(self):
        stage = synthetic_stage((1, 1, 1, "1/2", "3/4"))
        solved = mixed.solve_stage(stage, statuses="FIFIP")
        self.assertEqual(solved.positive_cells, ())
        self.assertFalse(solved.lower_verified)
        self.assertEqual({cell.full_perfect for cell in solved.zero_cells},
                         {(0, 2), (0, 1, 2)})
        cell = next(cell for cell in solved.zero_cells if cell.full_perfect == (0, 2))
        self.assertEqual(cell.blocks, ((1, 2), (3, 4, 0)))
        profile = cell.profile()
        self.assertEqual(profile[0][1], 1)
        self.assertEqual(profile[2][3], 1)
        self.assertEqual(profile[1][2], sp.Rational(1, 2))
        self.assertEqual(profile[3][4], sp.Rational(1, 2))
        self.assertEqual(profile[4][None], 1)
        for candidate in solved.zero_cells:
            self.assertTrue(games.stage_is_equilibrium(stage, candidate.profile()))

    def test_a_second_perfect_shooters_off_path_response_is_not_discarded(self):
        stage = synthetic_stage((1, 1, 1), own=1)
        solved = mixed.solve_stage(stage, statuses="FFF")
        self.assertEqual(len(solved.zero_cells), 1)
        self.assertTrue(games.stage_is_equilibrium(stage, solved.zero_cells[0].profile()))
        changed = dict(stage.exits)
        changed[2, 0] = (0, 2, 1)
        altered = games.Stage(stage.game, stage.survivors, stage.order, changed, False)
        # B can pass and obtain 2 from C's hit instead of B's own payoff 1.
        # A's full perfect shot hides both actors in a single starting cycle.
        self.assertFalse(games.stage_is_equilibrium(altered, (1, 2, 0)))
        self.assertEqual(mixed.solve_stage(altered, statuses="FFF").cells, ())

    def test_old_solver_agrees_when_its_one_perfect_limit_applies(self):
        for accuracies in (("1/3", "2/3"), (1, "2/3"), ("1/3", 1)):
            stage = duel_stage((1, 0, F(1, 4)), (1, 0, F(3, 4)), accuracies)
            old, new = previous.solve_stage(stage), mixed.solve_stage(stage)
            self.assertEqual(len(new.cells), len(old.cells))
            self.assertEqual(new.all_pass, old.all_pass)
            self.assertEqual(new.cells[0].profile(), old.cells[0].profile())
        # Signed utilities with opposing rankings have no stationary solution.
        stage = duel_stage((F(1, 2), 0, 1), (F(1, 2), 1, 0), ("1/3", "2/3"))
        self.assertEqual(mixed.solve_stage(stage).cells, ())
        self.assertIsNone(mixed.solve_stage(stage).all_pass)

    def test_nonconsecutive_indices_and_reordered_cycle(self):
        game = games.build_game(("1/5", 1, "2/5", 1),
                                games.utility_table(4, lambda i, s: int(s == {i})),
                                order="DBAC")
        stage = games.build_stage(game, "BD", {})
        solved = mixed.solve_stage(stage)
        cell = solved.zero_cells[0]
        self.assertEqual(solved.players, (1, 3))
        self.assertEqual(cell.order, (3, 1))
        self.assertEqual(cell.full_perfect, (1, 3))
        self.assertEqual(set(cell.variables), {(1, 3), (3, 1)})
        self.assertEqual(cell.profile(), {1: {3: 1, None: 0}, 3: {1: 1, None: 0}})
        self.assertTrue(games.stage_is_equilibrium(stage, cell.profile()))

    def test_rational_stage_scope_is_explicit(self):
        stage = duel_stage((1, 0, 0), (1, 0, 0))
        exits = dict(stage.exits)
        exits[0, 1] = (sp.sqrt(2), 0)
        algebraic = games.Stage(stage.game, stage.survivors, stage.order, exits, False)
        with self.assertRaisesRegex(ValueError, "rational parameters"):
            mixed.solve_stage(algebraic)
        with self.assertRaisesRegex(ValueError, "P/F/I"):
            mixed.solve_stage(stage, statuses="FX")


if __name__ == "__main__":
    unittest.main()
