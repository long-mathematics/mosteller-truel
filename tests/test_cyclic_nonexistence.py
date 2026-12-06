"""Exact nonexistence and full-phase certificates for cyclic preferences."""

from fractions import Fraction as F
from math import prod
import unittest

import survivor_utilities as games
from certificates import cyclic_nonexistence as cyclic


class CyclicNonexistenceTests(unittest.TestCase):
    def test_distinct_imperfect_obstruction_and_strict_top_utilities(self):
        certificate = cyclic.certify_nonexistence()
        self.assertEqual(certificate.accuracies, (F(3, 4), F(4, 5), F(9, 10)))
        self.assertEqual(certificate.target_gaps,
                         (F(37, 247), F(1215, 3724), F(100, 637)))
        self.assertEqual(certificate.r, (F(4, 13), F(31, 76), F(19, 49)))
        self.assertEqual(certificate.a, (F(15, 19), F(40, 49), F(12, 13)))
        self.assertEqual(certificate.b, (F(9, 196), F(1, 52), F(1, 19)))
        self.assertTrue(all(value > 1 for value in certificate.kappa))
        self.assertEqual(certificate.product, F(527527, 170752))
        game = cyclic.strict_top_game(certificate.accuracies)
        for i in game.players:
            self.assertEqual(game.utilities[frozenset((i,))][i], 1)
            self.assertTrue(all(0 <= values[i] < 1 for survivors, values in game.utilities.items()
                                if survivors != frozenset((i,))))
        self.assertTrue(all(values == (0, 0, 0) for survivors, values in game.utilities.items()
                            if len(survivors) > 1))
        self.assertEqual(games.pure_stage_equilibria(cyclic.truel_stage(game)), ())

    def test_equal_accuracy_full_and_mixed_equilibria(self):
        for p, regime, shooting in (
            (F(1, 10), "full", F(1)),
            (F(1, 2), "full", F(1)),
            (F(3, 5), "mixed", F(20, 33)),
            (F(2, 3), "mixed", F(1, 4)),
            (F(7, 10), "mixed", F(10, 133)),
        ):
            with self.subTest(p=p):
                result = cyclic.symmetric_equilibrium(p)
                self.assertEqual((result.regime, result.shooting), (regime, shooting))
                game = cyclic.strict_top_game((p, p, p))
                self.assertTrue(games.is_equilibrium(game, result.profile))
                if regime == "mixed":
                    own_value = (1 - p + F(1, 4)) / (2 - p)
                    values = games.evaluate(game, result.profile)
                    for i in range(3):
                        self.assertEqual(values[frozenset(range(3)), i][i], own_value)

    def test_both_thresholds_retain_correct_endpoints(self):
        # t=1/5 makes the lower accuracy threshold exactly p=1/2.
        lower = cyclic.symmetric_equilibrium(F(1, 2), F(1, 5))
        self.assertEqual((lower.regime, lower.shooting), ("full", 1))
        self.assertTrue(games.is_equilibrium(
            cyclic.strict_top_game((F(1, 2),) * 3, F(1, 5)), lower.profile))
        for p, t in ((F(5, 7), F(1, 4)), (F(2, 3), F(1, 5))):
            upper = cyclic.symmetric_equilibrium(p, t)
            self.assertEqual(upper.regime, "none")
            self.assertIsNone(upper.profile)
            certificate = cyclic.certify_nonexistence((p, p, p), t)
            self.assertEqual(certificate.kappa, (1, 1, 1))
            self.assertEqual(certificate.product, 1)

    def test_nonexistence_above_upper_threshold_including_perfect_accuracy(self):
        for p in (F(3, 4), F(9, 10), F(1)):
            self.assertEqual(cyclic.symmetric_equilibrium(p).regime, "none")
            certificate = cyclic.certify_nonexistence((p,) * 3)
            self.assertGreater(certificate.product, 1)
        perfect = cyclic.certify_nonexistence((1, 1, 1))
        self.assertEqual(perfect.r, (F(1, 4),) * 3)
        self.assertEqual(perfect.a, (F(1),) * 3)
        self.assertEqual(perfect.b, (F(0),) * 3)
        self.assertEqual(perfect.product, 27)

    def test_embedding_into_a_larger_game_preserves_the_obstruction(self):
        p = (F(3, 4), F(4, 5), F(9, 10), F(1, 5), F(2, 5))
        embedded = cyclic.certify_nonexistence(p)
        original = cyclic.certify_nonexistence(p[:3])
        self.assertEqual((embedded.r, embedded.a, embedded.b, embedded.product),
                         (original.r, original.a, original.b, original.product))
        game = cyclic.strict_top_game(p)
        for i in game.players:
            self.assertEqual(game.utilities[frozenset((i,))][i], 1)
            self.assertTrue(all(values[i] < 1 for survivors, values in game.utilities.items()
                                if survivors != frozenset((i,))))
        self.assertTrue(all(values == (0,) * 5 for survivors, values in game.utilities.items()
                            if len(survivors) > 1))

    def test_certificate_does_not_claim_a_converse_or_accept_invalid_parameters(self):
        with self.assertRaises(ValueError):
            cyclic.certify_nonexistence((F(2, 3),) * 3)
        for p, t in ((0, F(1, 4)), (2, F(1, 4)), (F(1, 2), 0),
                     (F(1, 2), F(1, 2))):
            with self.assertRaises(ValueError):
                cyclic.symmetric_equilibrium(p, t)


if __name__ == "__main__":
    unittest.main()

