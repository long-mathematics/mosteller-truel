"""Exact checks of arbitrary survivor-set utilities and complete deviations."""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import unittest

import coexistence
import four_player
import survivor_utilities as general


def states(count):
    return tuple((frozenset(subset), player)
                 for size in range(1, count + 1)
                 for subset in combinations(range(count), size) for player in subset)


def independent_values(game, profile):
    """Solve one global absorbing-chain system, rather than subset recurrences."""
    count = len(game.p)
    rows = {}
    for subset, strategies in profile.items():
        subset = frozenset("ABCD".index(i) if isinstance(i, str) else i for i in subset)
        rows[subset] = {}
        strategies = strategies if isinstance(strategies, dict) else dict(zip(sorted(subset), strategies))
        for player, strategy in strategies.items():
            player = "ABCD".index(player) if isinstance(player, str) else player
            strategy = strategy if isinstance(strategy, dict) else {strategy: 1}
            rows[subset][player] = {
                ("ABCD".index(target) if isinstance(target, str) else target): F(probability)
                for target, probability in strategy.items()}
    absorbing, transient = {}, []
    for subset, player in states(count):
        if len(subset) == 1 or all(row.get(None, 0) == 1 for row in rows[subset].values()):
            absorbing[subset, player] = game.utilities[subset]
        else:
            transient.append((subset, player))
    index = {state: i for i, state in enumerate(transient)}
    width = len(transient)
    matrix = [[F(i == j) for j in range(width)] + [F(0)] * count for i in range(width)]

    def following(subset, shooter):
        offset = game.order.index(shooter)
        return next(game.order[(offset + d) % count] for d in range(1, count + 1)
                    if game.order[(offset + d) % count] in subset)

    for state, row_number in index.items():
        subset, shooter = state
        transitions = {}
        for target, mass in rows[subset][shooter].items():
            if target is None:
                destination = (subset, following(subset, shooter))
                transitions[destination] = transitions.get(destination, F(0)) + mass
            else:
                hit = mass * game.p[shooter]
                remaining = subset - {target}
                for destination, probability in (
                        ((remaining, following(remaining, shooter)), hit),
                        ((subset, following(subset, shooter)), mass - hit)):
                    transitions[destination] = transitions.get(destination, F(0)) + probability
        for destination, probability in transitions.items():
            if destination in absorbing:
                for player, value in enumerate(absorbing[destination]):
                    matrix[row_number][width + player] += probability * value
            else:
                matrix[row_number][index[destination]] -= probability
    for column in range(width):
        pivot = next(row for row in range(column, width) if matrix[row][column])
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        factor = matrix[column][column]
        matrix[column] = [x / factor for x in matrix[column]]
        for row in range(width):
            if row != column:
                factor = matrix[row][column]
                matrix[row] = [x - factor * y for x, y in zip(matrix[row], matrix[column])]
    return dict(absorbing) | {state: tuple(matrix[row][width:]) for state, row in index.items()}


def independent_global_deviation_check(game, profile):
    """Enumerate all of each player's complete pure stationary policies.

    Unlike the production verifier, a candidate here changes all controlled
    survivor-set rows simultaneously, and is evaluated by global Gaussian
    elimination. For three players this enumerates twelve policies per player.
    The input uses index-keyed row mappings and frozenset subset keys.
    """
    original = independent_values(game, profile)
    for player in game.players:
        controlled = tuple(s for s in profile if player in s)
        for actions in product(*((None,) + tuple(sorted(s - {player})) for s in controlled)):
            alternate = {s: dict(rows) for s, rows in profile.items()}
            for survivors, action in zip(controlled, actions):
                alternate[survivors][player] = action
            changed = independent_values(game, alternate)
            if any(value[player] > original[state][player] for state, value in changed.items()):
                return False
    return True


class SurvivorUtilitiesTests(unittest.TestCase):
    def test_duel_baseline_and_exact_expected_utilities(self):
        game = general.build_game(("1/3", "2/3"), {
            "A": (1, 0), "B": (0, 1), "AB": (0, 0),
        })
        profile = {"AB": {"A": "B", "B": "A"}}
        values = general.evaluate(game, profile)
        self.assertEqual(values[frozenset((0, 1)), 0], (F(3, 7), F(4, 7)))
        self.assertEqual(values[frozenset((0, 1)), 1], (F(1, 7), F(6, 7)))
        self.assertTrue(general.is_equilibrium(game, profile))
        stage = general.build_stage(game, "AB", {})
        self.assertEqual(tuple(e.profile for e in general.pure_stage_equilibria(stage)), ({0: 1, 1: 0},))

    def test_negative_utilities_and_one_active_mixtures(self):
        game = general.build_game(("1/2", "3/4"), {
            "A": (-3, 4), "B": (-7, -2), "AB": (-5, -8),
        })
        for probability in (F(1, 7), F(1)):
            profile = {"AB": ({None: 1 - probability, "B": probability}, None)}
            self.assertTrue(general.is_equilibrium(game, profile))
            self.assertEqual(general.evaluate(game, profile)[frozenset((0, 1)), 1], (-3, 4))
        found = general.pure_stage_equilibria(general.build_stage(game, "AB", {}))
        self.assertEqual(tuple(e.profile for e in found), ({0: 1, 1: None},))

    def test_forever_pass_deviation_missed_by_one_shot_inequalities(self):
        game = general.build_game(("1/2", "3/4"), {
            "A": (0, 0), "B": (0, 0), "AB": (1, 1),
        })
        certificate = general.equilibrium_certificate(game, {"AB": ("B", None)})
        # Every one-shot action has value zero if A resumes shooting later.
        # Permanent passing instead keeps both players alive and earns one.
        self.assertFalse(certificate.is_equilibrium)
        self.assertEqual({(d.player, d.action, d.gain) for d in certificate.deviations}, {(0, None, F(1))})
        self.assertTrue(general.is_equilibrium(game, {"AB": (None, None)}))

    def test_no_stationary_equilibrium_example_has_no_pure_equilibrium(self):
        game = general.build_game(("1/3", "2/3"), {
            "A": (F(1, 2), 1), "B": (0, F(1, 2)), "AB": (1, 0),
        })
        self.assertEqual(general.pure_stage_equilibria(general.build_stage(game, "AB", {})), ())
        # These sample rejections are a software check, not a proof of mixed
        # nonexistence; the exact duel best-response classification proves it.
        for x, y in product((F(0), F(1, 3), F(1)), repeat=2):
            profile = {"AB": ({None: 1-x, 1: x}, {None: 1-y, 0: y})}
            self.assertFalse(general.is_equilibrium(game, profile))

    def test_dead_player_externalities_and_eventual_survivor_distribution(self):
        table = general.utility_table(3, lambda i, survivors: 1 if i in survivors else 7)
        game = general.build_game(("1/4", "1/2", "3/4"), table)
        profile = {"AB": (None, None), "AC": (None, None), "BC": (None, None),
                   "ABC": ("B", None, None)}
        values = general.evaluate(game, profile)
        distributions = general.outcome_probabilities(game, profile)
        for start in range(3):
            self.assertEqual(values[frozenset(range(3)), start], (1, 7, 1))
            self.assertEqual(distributions[frozenset(range(3)), start], {frozenset((0, 2)): F(1)})
        self.assertTrue(general.is_equilibrium(game, profile))
        for state, outcomes in distributions.items():
            self.assertEqual(sum(outcomes.values()), 1)
            for i in range(3):
                self.assertEqual(sum(probability * game.utilities[survivors][i]
                                     for survivors, probability in outcomes.items()), values[state][i])

    def test_global_markov_chain_independent_evaluation(self):
        table = general.utility_table(3, lambda i, survivors:
                                      (i + 2) * sum(2 ** j for j in survivors) - 11 * (i in survivors))
        game = general.build_game(("1/4", "1/2", 1), table, order="CAB")
        profile = {
            "AB": (None, None),
            "AC": ({None: F(1, 3), "C": F(2, 3)}, "A"),
            "BC": ("C", {None: F(2, 5), "B": F(3, 5)}),
            "ABC": ({"B": F(1, 2), "C": F(1, 2)},
                    {None: F(1, 3), "C": F(2, 3)}, "B"),
        }
        values = general.evaluate(game, profile)
        self.assertEqual(values, independent_values(game, profile))
        distributions = general.outcome_probabilities(game, profile)
        for state, outcomes in distributions.items():
            self.assertEqual(sum(outcomes.values()), 1)
            self.assertTrue(all(probability > 0 for probability in outcomes.values()))
            self.assertEqual(values[state], tuple(sum(mass * game.utilities[s][i] for s, mass in outcomes.items())
                                                  for i in range(3)))

    def test_classical_truel_and_coexistence_continuations(self):
        p = (F(3, 10), F(1), F(1, 2))
        pair_rows = {pair: tuple(next(j for j in pair if j != i) for i in pair)
                     for pair in combinations(range(3), 2)}
        for coexist in (F(0), F(7, 10), F(1)):
            table = general.utility_table(3, lambda i, s: F(0) if i not in s else
                                          (F(1) if len(s) == 1 else coexist))
            game = general.build_game(p, table)
            for top in ((None, 2, 1), (None, None, None)):
                profile = dict(pair_rows) | {frozenset(range(3)): top}
                expected = coexistence.evaluate(p, top, coexist)
                actual = general.evaluate(game, profile)
                self.assertEqual(tuple(actual[frozenset(range(3)), i] for i in range(3)), expected)
                self.assertEqual(general.is_equilibrium(game, profile),
                                 coexistence.is_equilibrium(p, top, coexist))

    def test_four_player_complete_mixed_equilibrium(self):
        p = ("4/5", "3/4", "7/10", "9/10")
        classic = four_player.build_game(p, order="ABCD")
        table = general.utility_table(4, lambda i, s: F(s == frozenset((i,))))
        game = general.build_game(p, table)
        profile = {pair: tuple(next(j for j in pair if j != i) for i in pair)
                   for pair in combinations(range(4), 2)}
        for continuation in classic.continuations:
            survivors = continuation.family.survivors
            rows = []
            for strategy in continuation.profile:
                if isinstance(strategy, dict):
                    rows.append({None if target is None else survivors[target]: mass
                                 for target, mass in strategy.items()})
                else:
                    rows.append(None if strategy is None else survivors[strategy])
            profile[survivors] = tuple(rows)
        x, y = F(15185, 19988), F(290, 1323)
        top = ({None: 1-x, 3: x}, 2, 3, {None: 1-y, 0: y})
        profile["ABCD"] = top
        certificate = general.equilibrium_certificate(game, profile)
        self.assertTrue(certificate.is_equilibrium)
        self.assertEqual(len(certificate.verified_subsets), 11)
        self.assertEqual(tuple(certificate.values[frozenset(range(4)), i] for i in range(4)),
                         four_player.evaluate(classic, top))
        stage = general.build_stage(game, "ABCD", profile)
        self.assertTrue(stage.lower_verified)
        self.assertEqual(tuple(stage.exits[i, j] for i in range(4) for j in range(4) if i != j),
                         tuple(classic.exits[i, j] for i in range(4) for j in range(4) if i != j))
        found = general.pure_stage_equilibria(stage)
        self.assertEqual({tuple(e.profile[i] for i in range(4)) for e in found},
                         {(None, 2, 3, None), (3, 2, 3, 0)})
        # At least two actors are active at every nonsingleton state. Every
        # unilateral deviation still reaches a singleton, so even extreme
        # nonsingleton utilities leave all incentives and actual values intact.
        extreme_table = general.utility_table(4, lambda i, s: table[s][i] if len(s) == 1
                                              else (-1) ** (i + len(s)) * 10 ** 12 * sum(2 ** j for j in s))
        extreme_game = general.build_game(p, extreme_table)
        self.assertEqual(general.evaluate(extreme_game, profile), certificate.values)
        self.assertTrue(general.is_equilibrium(extreme_game, profile))

    def test_pair_specific_survival_values_and_affine_invariance(self):
        table = general.utility_table(3, lambda i, s: F(i in s and
                                      (len(s) == 1 or s == frozenset((0, 2)))))
        game = general.build_game(("1/4", "1/2", "3/4"), table)
        profile = {"AB": ("B", "A"), "AC": (None, None), "BC": ("C", "B"),
                   "ABC": ("B", "C", "B")}
        stage = general.build_stage(game, "ABC", profile)
        self.assertEqual(tuple(e.profile for e in general.pure_stage_equilibria(stage)),
                         ({0: 1, 1: 2, 2: 1},))
        values = general.evaluate(game, profile)
        self.assertEqual(values[frozenset(range(3)), 0], (F(109, 145), F(36, 145), F(17, 29)))
        self.assertTrue(general.is_equilibrium(game, profile))
        scales, shifts = (F(2), F(3), F(1, 2)), (F(-4), F(1), F(-2))
        transformed = general.build_game(game.p, {
            s: tuple(scales[i] * table[s][i] + shifts[i] for i in range(3)) for s in table})
        transformed_values = general.evaluate(transformed, profile)
        self.assertEqual(transformed_values, {
            state: tuple(scales[i] * value[i] + shifts[i] for i in range(3))
            for state, value in values.items()})
        self.assertTrue(general.is_equilibrium(transformed, profile))

    def test_stagewise_certificate_matches_all_global_pure_deviations(self):
        rng = Random(20261206)
        count = 3
        subsets = tuple(frozenset(s) for size in (2, 3)
                        for s in combinations(range(count), size))
        cases = []
        mixed = {s: {i: {None: F(1, 2), min(s - {i}): F(1, 2)} for i in s} for s in subsets}
        constant = general.utility_table(count, lambda i, s: 2 - 3 * i)
        cases.append((general.build_game(("1/3", "2/3", 1), constant), mixed))
        peaceful = {s: {i: None for i in s} for s in subsets}
        survival = general.utility_table(count, lambda i, s: F(i in s))
        cases.append((general.build_game(("1/3", "2/3", 1), survival), peaceful))
        for _ in range(6):
            table = general.utility_table(count, lambda i, s: rng.randint(-4, 4))
            profile = {}
            for survivors in subsets:
                profile[survivors] = {}
                for player in survivors:
                    actions = (None,) + tuple(sorted(survivors - {player}))
                    first, second = rng.choice(actions), rng.choice(actions)
                    profile[survivors][player] = first if first == second else {first: F(1, 3), second: F(2, 3)}
            cases.append((general.build_game(("1/3", 1, 1), table, order="ACB"), profile))
        outcomes = set()
        for game, profile in cases:
            actual = general.is_equilibrium(game, profile)
            expected = independent_global_deviation_check(game, profile)
            self.assertEqual(actual, expected)
            outcomes.add(actual)
        self.assertEqual(outcomes, {False, True})

    def test_lower_selection_must_be_a_consistent_equilibrium(self):
        game = general.build_game(("1/4", "1/2", "3/4"),
                                  general.utility_table(3, lambda i, s: F(s == frozenset((i,)))))
        lower = {"AB": (None, None), "AC": ("C", "A"), "BC": ("C", "B")}
        with self.assertRaises(ValueError):
            general.build_stage(game, "ABC", lower)
        conditional = general.build_stage(game, "ABC", lower, verify_lower=False)
        self.assertFalse(conditional.lower_verified)
        self.assertEqual(conditional.exits[2, 0], (F(0), F(4, 7), F(3, 7)))
        with self.assertRaises(ValueError):
            general.build_stage(game, "ABC", {"AC": ("C", "A"), "BC": ("C", "B")})

    def test_tied_perfect_accuracies_and_input_validation(self):
        table = general.utility_table(3, lambda i, s: F(i in s))
        game = general.build_game((1, 1, 1), table, order="CBA")
        profile = {"AB": (None, None), "AC": (None, None), "BC": (None, None),
                   "ABC": (None, None, None)}
        self.assertTrue(general.is_equilibrium(game, profile))
        with self.assertRaises(ValueError):
            general.build_game((0, 1, 1), table)
        with self.assertRaises(ValueError):
            general.build_game((1, 1, 1), table, order="ABB")
        with self.assertRaises(ValueError):
            general.build_game((1, 1), {"A": (1, 0), "B": (0, 1)})
        with self.assertRaises(ValueError):
            general.evaluate(game, profile | {"ABC": ("A", None, None)})
        with self.assertRaises(ValueError):
            general.evaluate(game, profile | {"ABC": ({None: F(1, 2)}, None, None)})
        with self.assertRaises(ValueError):
            general.build_stage(game, "A", {})


if __name__ == "__main__":
    unittest.main()
