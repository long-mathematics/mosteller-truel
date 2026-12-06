"""Exact proof-certificate check for stationary four-player existence."""

import unittest

from certificates.four_player_existence import verify_certificate


class FourPlayerExistenceCertificate(unittest.TestCase):
    def test_exact_bernstein_positivity_certificate(self):
        # This constructs the integer numerator from its factored identity,
        # checks every Bernstein coefficient exactly, and reconstructs every
        # power-basis coefficient. It is not a numerical sample of parameters.
        result = verify_certificate()
        self.assertTrue(result["all_coefficients_nonnegative"])
        self.assertEqual(result["strict_positive_term"], "t^7")
        self.assertEqual(result["strict_term_coefficient"], 1)


if __name__ == "__main__":
    unittest.main()
