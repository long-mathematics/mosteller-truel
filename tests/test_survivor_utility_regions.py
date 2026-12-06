"""Independent utility-region boundaries and comparison with payoff certificates."""

from fractions import Fraction as F
from itertools import combinations
import random
import unittest

import survivor_utilities as games
from survivor_utility_regions import utility_region


class SurvivorUtilityRegionTests(unittest.TestCase):
    def test_duel_shooting_region_has_no_coexistence_restriction(self):
        game = games.build_game(("1/3", "2/3"), {
            "A": (1, 0), "B": (0, 1), "AB": (0, 0),
        })
        region = utility_region(game, {"AB": ("B", "A")})
        self.assertEqual(len(region.inequalities), 4)
        rows = {(row.player, row.action): row for row in region.inequalities}
        self.assertEqual(rows[0, None].coefficients,
                         {frozenset((0,)): F(3, 7), frozenset((1,)): F(-3, 7)})
        self.assertEqual(rows[1, None].coefficients,
                         {frozenset((0,)): F(-6, 7), frozenset((1,)): F(6, 7)})
        self.assertEqual(rows[0, 1].coefficients, {})
        self.assertEqual(rows[1, 0].coefficients, {})
        self.assertTrue(region.contains({"A": (-3, -7), "B": (-5, -2),
                                         "AB": (1000000, -1000000)}))
        self.assertFalse(region.contains({"A": (0, 0), "B": (1, 1), "AB": (0, 0)}))

    def test_permanent_passing_detects_infinite_play_and_nonexistence_example(self):
        game = games.build_game(("1/3", "2/3"), {
            "A": (F(1, 2), 1), "B": (0, F(1, 2)), "AB": (1, 0),
        })
        region = utility_region(game, {"AB": ("B", None)})
        row = next(row for row in region.inequalities if row.player == 0 and row.action is None)
        self.assertEqual(row.coefficients,
                         {frozenset((0,)): F(1), frozenset((0, 1)): F(-1)})
        self.assertEqual(row.value(game), F(-1, 2))
        self.assertFalse(row.holds(game.utilities))
        self.assertFalse(region.contains(game))
        # The same profile is an equilibrium when A prefers eventual killing
        # to coexistence and B weakly prefers A's sole survival to B's own.
        supported = {"A": (-3, 4), "B": (-7, -2), "AB": (-5, -8)}
        self.assertTrue(region.contains(supported))
        self.assertTrue(games.is_equilibrium(games.build_game(game.p, supported),
                                            {"AB": ("B", None)}))

    def test_four_player_universal_pass_region_is_exact_survivor_monotonicity(self):
        count = 4
        table = games.utility_table(count, lambda i, s: len(s) if i in s else -100 - i)
        game = games.build_game(("1/5", "2/5", "3/5", 1), table, order="ACDB")
        profile = {subset: (None,) * size for size in range(2, count + 1)
                   for subset in combinations(range(count), size)}
        region = utility_region(game, profile)
        self.assertEqual(len(region.inequalities), 76)
        self.assertTrue(region.contains(table))
        for row in region.inequalities:
            expected = {} if row.action is None else {
                row.survivors: F(1), row.survivors - {row.action}: F(-1)}
            self.assertEqual(row.coefficients, expected)
            self.assertEqual(sum(row.coefficients.values()), 0)
        changed = dict(table)
        changed[frozenset((0, 1))] = (7, 2, -102, -103)
        self.assertFalse(region.contains(changed))
        self.assertTrue(any(row.player == 0 and row.survivors == frozenset((0, 1, 2))
                            and row.action == 2 for row in region.violations(changed)))

    def test_regions_equal_core_certificates_for_signed_utilities_and_mixed_profiles(self):
        # Include multiple perfect shooters, zero-prefix states, target mixtures,
        # peace continuations, and profiles that are not equilibria below the top.
        profiles = (
            {"AB": (None, None), "AC": (None, None), "BC": (None, None),
             "ABC": (None, None, None)},
            {"AB": ("B", "A"), "AC": (None, None), "BC": ("C", "B"),
             "ABC": ({None: F(1, 3), "B": F(2, 3)}, None, "B")},
            {"AB": ({None: F(1, 5), "B": F(4, 5)}, "A"),
             "AC": ("C", None), "BC": (None, "B"),
             "ABC": ({"B": F(1, 2), "C": F(1, 2)},
                     {None: F(2, 3), "C": F(1, 3)}, "A")},
        )
        blank = games.utility_table(3, lambda i, s: 0)
        rules = games.build_game((1, "2/3", 1), blank, order="CAB")
        regions = tuple(utility_region(rules, profile) for profile in profiles)
        random_source = random.Random(439107)
        tables = [games.utility_table(3, lambda i, s: F(random_source.randrange(-9, 10),
                                                        random_source.randrange(1, 5)))
                  for _ in range(16)]
        tables += [games.utility_table(3, lambda i, s: F(i in s)), blank]
        for profile, region in zip(profiles, regions):
            for table in tables:
                game = games.build_game(rules.p, table, order=rules.order)
                self.assertEqual(region.contains(table), games.is_equilibrium(game, profile))
            self.assertTrue(all(sum(row.coefficients.values()) == 0 for row in region.inequalities))

    def test_utility_independence_and_playerwise_affine_invariance(self):
        table = games.utility_table(3, lambda i, s: (i + 1) * len(s) - 5 * (i not in s))
        game = games.build_game(("1/4", "1/2", "3/4"), table)
        profile = {"AB": (None, None), "AC": ("C", "A"), "BC": ("C", "B"),
                   "ABC": ("B", "C", "B")}
        region = utility_region(game, profile)
        scales, shifts = (F(2), F(3, 2), F(7)), (F(-10), F(5), F(-1, 3))
        transformed = {s: tuple(scales[i] * values[i] + shifts[i] for i in range(3))
                       for s, values in table.items()}
        other = games.build_game(game.p, transformed)
        self.assertEqual(utility_region(other, profile), region)
        self.assertEqual(region.contains(table), region.contains(transformed))
        for row in region.inequalities:
            self.assertEqual(row.value(transformed), scales[row.player] * row.value(table))


if __name__ == "__main__":
    unittest.main()
