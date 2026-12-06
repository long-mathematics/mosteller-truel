"""Exact arbitrary-player pure enumeration and global best-response tests."""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import unittest

import coexistence
import n_player
import survivor_utilities as games


def all_subsets(count, minimum=2):
    return tuple(frozenset(s) for size in range(minimum, count + 1)
                 for s in combinations(range(count), size))


def signature(profile):
    return tuple((tuple(sorted(s)), tuple(rows[i] for i in sorted(s)))
                 for s, rows in sorted(profile.items(),
                                       key=lambda pair: (len(pair[0]), tuple(sorted(pair[0])))))


class NPlayerTests(unittest.TestCase):
    def test_pruning_preserves_all_stage_equilibria_and_tied_targets(self):
        rng = Random(9132)
        lower = {"AB": (None, None), "AC": (None, None), "BC": (None, None)}
        for p in (("1/4", "1/2", "3/4"), ("1", "1", "1/2")):
            for trial in range(5):
                table = games.utility_table(3, lambda i, s:
                                            0 if trial == 0 else rng.randrange(-3, 4))
                game = games.build_game(p, table, order="CAB")
                stage = games.build_stage(game, "ABC", lower, verify_lower=False)
                expected = games.pure_stage_equilibria(stage)
                actual = n_player.pure_stage_equilibria(stage)
                self.assertEqual({tuple(e.profile[i] for i in range(3)) for e in actual},
                                 {tuple(e.profile[i] for i in range(3)) for e in expected})
                if trial == 0:
                    self.assertEqual(len(actual), 27)
                    self.assertEqual(n_player.best_targets(stage),
                                     {0: (1, 2), 1: (0, 2), 2: (0, 1)})

    def test_complete_truel_enumeration_matches_independent_specialized_solver(self):
        p = ("1/4", "1/2", "3/4")
        game = games.build_game(p, games.utility_table(3, lambda i, s: int(i in s)))
        actual = tuple(n_player.iter_pure_equilibria(game))
        expected = coexistence.pure_equilibria(p, coexistence=1)
        actual_signatures = set()
        for eq in actual:
            peaceful = tuple(tuple(sorted(s)) for s in all_subsets(3)
                             if len(s) == 2 and all(a is None for a in eq.profile[s].values()))
            actual_signatures.add((tuple(eq.profile[frozenset(range(3))][i] for i in range(3)),
                                   peaceful))
            self.assertTrue(games.is_equilibrium(game, eq.profile))
            self.assertEqual(eq.values, games.evaluate(game, eq.profile))
        self.assertEqual(actual_signatures, {(eq.profile, eq.peaceful_pairs) for eq in expected})
        self.assertEqual(len(actual), 32)
        self.assertEqual(len({signature(eq.profile) for eq in actual}), 32)

    def test_lazy_limit_copies_profiles_and_preserves_lower_selection_multiplicity(self):
        game = games.build_game(("1/4", "1/2", "3/4"), games.utility_table(3, lambda i, s: 0))
        iterator = n_player.iter_pure_equilibria(game, max_results=3)
        first = next(iterator)
        saved = signature(first.profile)
        rest = tuple(iterator)
        self.assertEqual(len(rest), 2)
        self.assertEqual(signature(first.profile), saved)
        self.assertEqual(len({signature(eq.profile) for eq in (first,) + rest}), 3)
        self.assertEqual(tuple(n_player.iter_pure_equilibria(game, max_results=0)), ())
        for invalid in (-1, F(1, 2), True):
            with self.assertRaises(ValueError):
                tuple(n_player.iter_pure_equilibria(game, max_results=invalid))
        # Even identical lower values must not collapse distinct complete policies.
        duel = games.build_game(("1/3", "1/2"), games.utility_table(2, lambda i, s: 0))
        self.assertEqual(len(tuple(n_player.iter_pure_equilibria(duel))), 4)

    def test_a_bad_duel_blocks_every_complete_pure_extension(self):
        table = games.utility_table(3, lambda i, s: int(s == {i}))
        table[frozenset((0,))] = (F(1, 2), F(1), F(0))
        table[frozenset((1,))] = (F(0), F(1, 2), F(0))
        table[frozenset((0, 1))] = (F(1), F(0), F(0))
        game = games.build_game(("1/4", "1/2", "3/4"), table)
        self.assertEqual(tuple(n_player.iter_pure_equilibria(game)), ())
        # This software check is about pure profiles; the separate duel theorem
        # establishes that the particular obstruction also excludes mixed MPE.

    def test_global_best_response_matches_exhaustive_complete_pure_deviations(self):
        rng = Random(7723)
        subsets = all_subsets(3)
        for p in (("1/4", "1/2", "3/4"), ("1", "1", "1/2")):
            table = games.utility_table(3, lambda i, s: rng.randrange(-4, 5))
            game = games.build_game(p, table, order="BCA")
            profile = {
                s: {i: {None: F(1, 3), min(s - {i}): F(2, 3)} for i in s}
                for s in subsets
            }
            for player in range(3):
                best = n_player.best_response(game, profile, player)
                self.assertEqual(best.values, games.evaluate(game, best.profile))
                self.assertTrue(all(gain >= 0 for gain in best.gains.values()))
                controlled = tuple(s for s in subsets if player in s)
                maxima = {}
                for actions in product(*((None,) + tuple(sorted(s - {player}))
                                         for s in controlled)):
                    alternative = {s: dict(rows) for s, rows in profile.items()}
                    for s, action in zip(controlled, actions):
                        alternative[s][player] = action
                    values = games.evaluate(game, alternative)
                    for state, vector in values.items():
                        maxima[state] = max(maxima.get(state, vector[player]), vector[player])
                self.assertEqual({state: vector[player] for state, vector in best.values.items()},
                                 maxima)

    def test_best_response_detects_permanent_coexistence(self):
        game = games.build_game(("1/3", "2/3"), {
            "A": (0, 0), "B": (0, 0), "AB": (1, 1),
        })
        original = {"AB": ("B", None)}
        response = n_player.best_response(game, original, "A")
        self.assertEqual(response.profile[frozenset((0, 1))][0][None], 1)
        self.assertEqual(response.gains[frozenset((0, 1)), 0], 1)
        self.assertEqual(response.values[frozenset((0, 1)), 0], (1, 1))

    def test_five_player_complete_example_and_six_player_extension(self):
        p = ("1/5", "2/5", "3/5", "4/5", "1")
        game = games.build_game(p, games.utility_table(5, lambda i, s: int(s == {i})))
        all_pure = tuple(n_player.iter_pure_equilibria(game))
        self.assertEqual(len(all_pure), 1)
        eq = all_pure[0]
        full = frozenset(range(5))
        self.assertEqual(eq.profile[full], {0: None, 1: 4, 2: 1, 3: 4, 4: 3})
        self.assertEqual(eq.values[full, 0],
                         (F(69548459826479, 249402557421875),
                          F(25221866144, 117365909375),
                          F(4416835716, 13952590625),
                          F(54784, 345575), F(12168, 390625)))
        self.assertEqual(len(eq.profile), 26)
        self.assertEqual(len(eq.values), 80)
        self.assertTrue(games.is_equilibrium(game, eq.profile))
        for player in range(5):
            self.assertEqual(set(n_player.best_response(game, eq.profile, player).gains.values()), {0})
        p6 = ("1/6", "1/3", "1/2", "2/3", "5/6", "1")
        game6 = games.build_game(p6, games.utility_table(6, lambda i, s: int(s == {i})))
        example6 = next(n_player.iter_pure_equilibria(game6, max_results=1))
        self.assertEqual(example6.profile[frozenset(range(6))],
                         {0: 5, 1: 0, 2: 5, 3: 2, 4: 5, 5: 4})
        self.assertEqual(len(example6.profile), 57)
        self.assertTrue(games.is_equilibrium(game6, example6.profile))
        self.assertTrue(all(sum(vector) == 1 for vector in example6.values.values()))

    def test_singleton_game_has_one_empty_policy(self):
        game = games.build_game(("1/2",), {"A": (7,)})
        equilibria = tuple(n_player.iter_pure_equilibria(game))
        self.assertEqual(len(equilibria), 1)
        self.assertEqual(equilibria[0].profile, {})
        self.assertEqual(equilibria[0].values, {(frozenset((0,)), 0): (7,)})
        best = n_player.best_response(game, {}, 0)
        self.assertEqual(best.gains, {(frozenset((0,)), 0): 0})

    def test_four_player_sum_bound_does_not_extend_to_five(self):
        p = ("91/100", "93/100", "95/100", "97/100", "99/100")
        game = games.build_game(p, games.utility_table(5, lambda i, s: int(s == {i})))
        equilibrium = next(n_player.iter_pure_equilibria(game, max_results=1))
        self.assertTrue(games.is_equilibrium(game, equilibrium.profile))
        stage = games.build_stage(game, "ABCDE", equilibrium.profile)
        maxima = tuple(max(stage.exits[i, j][i] for j in stage.survivors - {i})
                       for i in game.players)
        self.assertTrue(all(value < F(1, 10) for value in maxima))
        self.assertEqual(sum(maxima), F(
            6066983812779173735249855467256850092220725579483011642,
            26951593506347396193792990364127337195852857721349327711))
        self.assertLess(sum(maxima), F(1, 2))


if __name__ == "__main__":
    unittest.main()

