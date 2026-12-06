"""Division-free and algebraic certificates for general finite nuels."""

from fractions import Fraction as F
from itertools import product
import unittest

import survivor_utilities as games

try:
    import sympy as sp
    from sympy.core.relational import Relational
    import n_player_mixed as mixed
except ImportError:
    sp = mixed = None


@unittest.skipIf(sp is None, "SymPy is an optional dependency.")
class NPlayerMixedTests(unittest.TestCase):
    def test_several_perfect_shooters_keep_off_path_incentives(self):
        game = games.build_game((1, 1), games.utility_table(2, lambda i, s: int(s == {i})))
        stage = games.build_stage(game, "AB", {})
        local = mixed.compile_stage(stage)
        whole = mixed.compile_game(game)
        for profile in product((None, 1), (None, 0)):
            expected = games.stage_is_equilibrium(stage, profile)
            self.assertEqual(local.contains(profile), expected)
            self.assertEqual(whole.contains({"AB": profile}), expected)
        self.assertTrue(local.contains((1, 0)))
        # If A is perfect, B's off-path action can be invisible from A's
        # starting state. Markov perfection still requires B to defend.
        self.assertFalse(local.contains((1, None)))
        self.assertEqual(local.cycle_failure.subs(local.substitutions((1, 0))), 0)

    def test_permanent_pass_guard_and_all_pass_incentives(self):
        game = games.build_game(("1/2", "3/4"), {
            "A": (F(1, 2), 1), "B": (0, 0), "AB": (1, 0),
        })
        stage = games.build_stage(game, "AB", {})
        local, whole = mixed.compile_stage(stage), mixed.compile_game(game)
        # A alone shooting has no profitable one-action deviation, but
        # permanent passing raises A's value from 1/2 to 1.
        self.assertFalse(local.contains((1, None)))
        self.assertFalse(whole.contains({"AB": (1, None)}))
        self.assertTrue(local.contains((None, None)))
        self.assertTrue(whole.contains({"AB": (None, None)}))
        baseline = games.build_game((1, 1), games.utility_table(2, lambda i, s: int(s == {i})))
        self.assertFalse(mixed.compile_game(baseline).contains({"AB": (None, None)}))

    def test_polynomial_stage_matches_complete_deviations_with_signed_values(self):
        game = games.build_game(("1/3", 1, 1), games.utility_table(
            3, lambda i, s: F((i + 2) * sum(j + 1 for j in s) - 5 * len(s), 7)),
            order="CAB")
        lower = {"AB": ({None: F(1, 2), "B": F(1, 2)}, "A"),
                 "AC": (None, None), "BC": ("C", "B")}
        stage = games.build_stage(game, "ABC", lower, verify_lower=False)
        system = mixed.compile_stage(stage)
        self.assertFalse(system.lower_verified)
        actions = ((None, 1, 2), (None, 0, 2), (None, 0, 1))
        profiles = list(product(*actions))
        profiles.append(({None: F(1, 3), 1: F(2, 3)},
                         {0: F(1, 4), 2: F(3, 4)}, None))
        for profile in profiles:
            self.assertEqual(system.contains(profile), games.stage_is_equilibrium(stage, profile))
            expected = games.evaluate_stage(stage, profile)
            self.assertEqual(system.evaluate(profile), expected)

    def test_global_compiler_is_quadratic_and_shares_lower_values(self):
        game = games.build_game(("1/3", "2/3", 1),
                                games.utility_table(3, lambda i, s: int(s == {i})))
        system = mixed.compile_game(game, symbolic_utilities=True)
        self.assertEqual(len(system.probabilities), 12)
        self.assertEqual(len(system.utility_symbols), 21)
        self.assertEqual(len(system.variables), 12 + 27 + 21)
        self.assertEqual(len(set(system.variables)), len(system.variables))
        for relation in system.formula.atoms(Relational):
            polynomial = sp.Poly(relation.lhs - relation.rhs, *system.variables)
            self.assertLessEqual(polynomial.total_degree(), 2)
        pair = frozenset((0, 1))
        shared = system.values[pair, 0, 0]
        self.assertIn(shared, system.stage_formulas[pair].free_symbols)
        self.assertIn(shared, system.stage_formulas[frozenset(range(3))].free_symbols)

    def test_symbolic_utility_parameters_change_incentives(self):
        game = games.build_game(("1/3", "2/3"), games.utility_table(2, lambda i, s: int(s == {i})))
        system = mixed.compile_game(game, symbolic_utilities=True)
        fight, peace = {"AB": ("B", "A")}, {"AB": (None, None)}
        self.assertTrue(system.contains(fight))
        self.assertFalse(system.contains(peace))
        survival = games.utility_table(2, lambda i, s: int(i in s))
        self.assertTrue(system.contains(fight, utilities=survival))
        self.assertTrue(system.contains(peace, utilities=survival))
        obstruction = {"A": (F(1, 2), 1), "B": (0, F(1, 2)), "AB": (1, 0)}
        self.assertFalse(system.contains(fight, utilities=obstruction))
        self.assertFalse(system.contains(peace, utilities=obstruction))
        with self.assertRaisesRegex(ValueError, "symbolic_utilities"):
            mixed.compile_game(game).contains(peace, utilities=survival)

    def test_all_pass_values_cannot_be_arbitrary_bellman_solutions(self):
        game = games.build_game((1, 1), games.utility_table(2, lambda i, s: int(i in s)))
        profile = {"AB": (None, None)}
        system = mixed.compile_game(game)
        self.assertTrue(system.contains(profile))
        wrong = system.evaluate(profile)
        wrong[frozenset((0, 1)), 0] = (2, 2)
        wrong[frozenset((0, 1)), 1] = (2, 2)
        # These values solve the closed cycle recurrence and all action
        # inequalities, but do not equal the specified coexistence payoff.
        self.assertFalse(system.contains(profile, values=wrong))

    def test_algebraic_continuations_retain_dead_player_externalities(self):
        game = games.build_game(("1/3", 1, 1), games.utility_table(
            3, lambda i, survivors: int(survivors == {1}) if i == 0 else i + 1))
        a, b = sp.sqrt(2) / 2, sp.sqrt(3) / 3
        profile = {
            "AB": (None, "A"),
            "AC": (None, None),
            "BC": ({None: 1 - a, "C": a}, {None: 1 - b, "B": b}),
            "ABC": ("C", "A", "B"),
        }
        system = mixed.compile_game(game)
        self.assertTrue(system.contains(profile))
        values = system.evaluate(profile)
        # A has already been eliminated but values B's sole survival.
        expected = (1 - b) * a / (a + b - a * b)
        self.assertEqual(sp.cancel(values[frozenset((1, 2)), 2][0] - expected), 0)
        self.assertEqual(sp.cancel(values[frozenset(range(3)), 1][0] - expected), 0)
        self.assertEqual(values[frozenset((0, 2)), 0], (0, 2, 3))
        survivors = frozenset(range(3))
        exits = {(i, j): values[survivors - {j}, games._next(game, survivors - {j}, i)]
                 for i in survivors for j in survivors if i != j}
        stage = games.Stage(game, survivors, game.order, exits, True)
        local = mixed.compile_stage(stage)
        self.assertTrue(local.contains(profile["ABC"]))
        self.assertEqual(local.evaluate(profile["ABC"]),
                         {i: values[survivors, i] for i in survivors})

    def test_five_player_system_and_multiple_perfect_survival_equilibrium(self):
        game = games.build_game((1, 1, "1/2", "1/2", "3/4"),
                                games.utility_table(5, lambda i, s: int(i in s)))
        profile = {s: {i: None for i in s} for s in games._subsets(game.players, minimum_size=2)}
        system = mixed.compile_game(game)
        self.assertEqual(len(system.probabilities), 160)
        self.assertEqual(len(system.variables), 160 + 375)
        self.assertEqual(len(system.stage_formulas), 26)
        self.assertTrue(system.contains(profile))
        self.assertEqual(system.evaluate(profile), games.evaluate(game, profile))

    def test_algebraic_input_validation(self):
        game = games.build_game(("1/2", "3/4"), games.utility_table(2, lambda i, s: 0))
        local = mixed.compile_stage(games.build_stage(game, "AB", {}))
        root = sp.CRootOf(sp.Symbol("t") ** 3 - sp.Symbol("t") - 1, 0) / 2
        self.assertTrue(local.contains(({1: root, None: 1 - root}, 0)))
        with self.assertRaisesRegex(ValueError, "algebraic"):
            local.contains(({1: sp.pi / 4, None: 1 - sp.pi / 4}, 0))
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            local.contains(({1: 2, None: -1}, 0))
        with self.assertRaisesRegex(ValueError, "every nonterminal"):
            mixed.compile_game(game).contains({})


if __name__ == "__main__":
    unittest.main()

