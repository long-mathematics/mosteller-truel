"""Independent exact checks of four-player continuation and flow classification."""

import contextlib
from fractions import Fraction as F
import io
from itertools import product
import unittest

import four_player as four
import truel


def solve(matrix, rhs):
    n = len(matrix)
    rows = [list(map(F, row)) + list(map(F, values)) for row, values in zip(matrix, rhs)]
    for column in range(n):
        pivot = next(row for row in range(column, n) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        factor = rows[column][column]
        rows[column] = [value / factor for value in rows[column]]
        for row in range(n):
            if row != column:
                factor = rows[row][column]
                rows[row] = [x - factor * y for x, y in zip(rows[row], rows[column])]
    return tuple(tuple(row[n:]) for row in rows)


def independent_values(game, profile):
    """Four separate recurrences, using directly evaluated lower truels."""
    distributions = tuple(row if isinstance(row, dict) else {row: F(1)} for row in profile)
    if all(row.get(None, 0) == 1 for row in distributions):
        return ((F(0),) * 4,) * 4
    matrix, rhs = [], []
    for actor in range(4):
        following = game.order[(game.order.index(actor) + 1) % 4]
        mass = sum(value for target, value in distributions[actor].items() if target is not None)
        row = [F(actor == i) for i in range(4)]
        row[following] -= 1 - game.p[actor] * mass
        reward = [F(0)] * 4
        for victim, probability in distributions[actor].items():
            if victim is None:
                continue
            continuation = game.continuations[victim]
            family = continuation.family
            lower = truel.evaluate(tuple(game.p[i] for i in family.survivors),
                                   continuation.profile, family.order)
            offset = game.order.index(actor)
            next_survivor = next(game.order[(offset + step) % 4] for step in range(1, 4)
                                 if game.order[(offset + step) % 4] != victim)
            values = lower[family.survivors.index(next_survivor)]
            for local, survivor in enumerate(family.survivors):
                reward[survivor] += game.p[actor] * probability * values[local]
        matrix.append(row)
        rhs.append(reward)
    return solve(matrix, rhs)


class FourPlayerTests(unittest.TestCase):
    def test_targeting_weakest_counterexample(self):
        game = four.build_game(("1/4", "1/2", "3/4", "1"))
        found = four.pure_full_equilibria(game)
        self.assertEqual(tuple(e.profile for e in found), ((3, 0, 3, 2),))
        self.assertEqual(tuple(game.exits[1, j][1] for j in (0, 2, 3)),
                         (F(31, 56), F(0), F(3, 35)))
        self.assertEqual(found[0].values[0],
                         (F(25853, 116480), F(117, 280), F(405, 1456), F(21, 256)))
        gaps = four.action_gaps(game, found[0].profile)
        self.assertTrue(all(gap > 0 for (i, action), gap in gaps.items()
                            if action != found[0].profile[i]))

    def test_generic_mixed_equilibrium_and_pure_multiplicity(self):
        game = four.build_game(("4/5", "3/4", "7/10", "9/10"))
        x, y = F(15185, 19988), F(290, 1323)
        profile = ({None: 1-x, 3: x}, 2, 3, {None: 1-y, 0: y})
        self.assertEqual(four.best_targets(game), ((3,), (2,), (3,), (0,)))
        self.assertTrue(four.is_equilibrium(game, profile))
        self.assertTrue(four.is_equilibrium_by_complete_deviations(game, profile))
        gaps = four.action_gaps(game, profile)
        self.assertEqual(gaps[0, None], 0)
        self.assertEqual(gaps[3, None], 0)
        self.assertGreater(gaps[1, None], 0)
        self.assertGreater(gaps[2, None], 0)
        self.assertEqual(set(e.profile for e in four.pure_full_equilibria(game)),
                         {(None, 2, 3, None), (3, 2, 3, 0)})
        values = four.evaluate(game, profile)
        self.assertEqual(values[0][0], F(48, 893))
        self.assertEqual(values[3][3], F(81, 1261))
        self.assertTrue(all(sum(row) == 1 for row in values))

    def test_independent_linear_values_and_eliminated_turn_skipping(self):
        cases = ((("1/4", "1/2", "3/4", "1"), "ACDB"),
                 (("4/5", "3/4", "7/10", "9/10"), "DABC"))
        profiles = ((None, None, None, None), (3, 0, 3, 2),
                    ({None: F(1, 3), 1: F(2, 3)}, {2: F(1, 2), 3: F(1, 2)},
                     0, {None: F(3, 4), 1: F(1, 4)}))
        for p, order in cases:
            game = four.build_game(p, order)
            for profile in profiles:
                self.assertEqual(four.evaluate(game, profile), independent_values(game, profile))

    def test_complete_deviation_and_bellman_certificates_agree(self):
        game = four.build_game(("1/5", "2/5", "3/5", "4/5"))
        for profile in four.PURE_PROFILES:
            self.assertEqual(four.is_equilibrium(game, profile),
                             four.is_equilibrium_by_complete_deviations(game, profile))
        self.assertFalse(four.is_equilibrium(game, (None,) * 4))

    def test_explicit_indifferent_continuations_and_affine_interpolation(self):
        p = ("4/69", "1/3", "4/5", "1/2")
        family = four.continuation_families(p)[3]
        self.assertTrue(family.indifferent)
        with self.assertRaises(ValueError):
            four.build_game(p)
        for eta in (F(0), F(2, 5), F(1)):
            probability = family.shoot_from_interpolation(eta)
            self.assertEqual(family.interpolation_from_shoot(probability), eta)
            by_eta = four.build_game(p, weak_interpolation={"D": eta})
            by_probability = four.build_game(p, weak_shoot={"D": probability})
            self.assertEqual(by_eta.exits, by_probability.exits)
            selected = by_eta.continuations[3]
            direct = truel.evaluate(tuple(by_eta.p[i] for i in family.survivors),
                                    selected.profile, family.order)
            self.assertEqual(direct, family.interpolated_values(eta))
        with self.assertRaises(ValueError):
            four.build_game(p, weak_shoot={"D": 0}, weak_interpolation={"D": 0})
        records = four.pure_equilibria(("1/4", "1/3", "1", "1/2"))
        self.assertEqual({(e.game.continuations[3].weak_shoot, e.profile) for e in records},
                         {(F(0), (2, 0, 3, 2)), (F(1), (2, 0, 1, 2)), (F(1), (2, 0, 3, 2))})

    def test_target_ties_and_their_mixed_family(self):
        game = four.build_game(("2/5", "9/10", "1/5", "1/4"))
        self.assertEqual(four.best_targets(game), ((1,), (0, 3), (1,), (2,)))
        for probability in (F(0), F(2, 7), F(1)):
            profile = (1, {0: probability, 3: 1-probability}, 1, 2)
            self.assertTrue(four.is_equilibrium(game, profile))
            point = four.encode_flow(game, profile)
            template = four.flow_template(game, "FFFF")
            self.assertEqual(len(template.variables), 5)
            self.assertTrue(template.at(point.Q).contains(point))

    def test_flow_roundtrip_and_perfect_last_anchor(self):
        for order in ("ABCD", "CADB"):
            game = four.build_game(("1/4", "1/2", "3/4", "1"), order)
            profiles = ((3, 0, 3, 2), (None,) * 4,
                        ({None: F(2, 3), 1: F(1, 3)}, 2, 0, {None: F(1, 2), 1: F(1, 2)}))
            self.assertEqual(four.flow_order(game)[-1], 3)
            for profile in profiles:
                point = four.encode_flow(game, profile)
                recovered = four.decode_flow(game, point.Q, point.masses)
                self.assertEqual(four._profile(recovered), four._profile(profile))
                self.assertEqual(four.encode_flow(game, recovered), point)
            point = four.encode_flow(game, profiles[0])
            self.assertEqual(point.Q, 0)
            self.assertTrue(four.flow_template(game, "FFFF").at(0).contains(point)
                            == four.is_equilibrium(game, profiles[0]))
        with self.assertRaises(ValueError):
            four.decode_flow(game, 0, {(0, 1): F(1)})
        # A perfect last shooter has value equal to its own hit reward even
        # when passing improves it. The canceled last-row condition at Q=0
        # must still reject that candidate.
        game = four.build_game(("1/10", "2/5", "3/10", "1"))
        profile = (None, None, 0, 1)
        self.assertEqual(four.action_gaps(game, profile)[3, None], F(-399, 10000))
        point = four.encode_flow(game, profile)
        self.assertEqual(point.Q, 0)
        self.assertFalse(four.flow_template(game, "PPFF").at(0).contains(point))

    def test_flow_classification_matches_exact_certificate(self):
        for p in (("1/4", "1/2", "3/4", "1"), ("4/5", "3/4", "7/10", "9/10")):
            game = four.build_game(p)
            targets = tuple(row[0] for row in four.best_targets(game))
            for probabilities in product((F(0), F(1, 2), F(1)), repeat=4):
                if not any(probabilities):
                    continue
                profile = tuple({None: 1-s, target: s} for s, target in zip(probabilities, targets))
                status = tuple("P" if s == 0 else "F" if s == 1 else "I" for s in probabilities)
                point = four.encode_flow(game, profile)
                polytope = four.flow_template(game, status).at(point.Q)
                self.assertEqual(polytope.contains(point), four.is_equilibrium(game, profile),
                                 (p, probabilities))
        with self.assertRaises(ValueError):
            four.flow_template(game, "PPPP").at(1)

    def test_validation_and_cli(self):
        with self.assertRaises(ValueError):
            four.build_game(("1/2", "1/2", "3/4", "1"))
        with self.assertRaises(ValueError):
            four.build_game((0, "1/2", "3/4", 1))
        game = four.build_game(("1/4", "1/2", "3/4", "1"))
        with self.assertRaises(ValueError):
            four.evaluate(game, (0, 2, 3, 0))
        with self.assertRaises(ValueError):
            four.flow_template(game, "FFFX")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            four.main(["1/4", "1/2", "3/4", "1"])
        self.assertIn("Complete pure stationary equilibria: 1.", output.getvalue())
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            four.main(["4/5", "3/4", "7/10", "9/10",
                       "--mix", "A=15185/19988,D=290/1323"])
        self.assertIn("Stationary equilibrium: True.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
