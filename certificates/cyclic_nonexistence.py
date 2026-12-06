"""Exact cyclic nonexistence certificates with strict preference for sole survival.

Every singleton winner gets utility 1. Among the first three players, the
player immediately after that winner in the ABC cycle also gets t. All other
utilities, including every draw, are zero. For 0<t<1/2 this preserves each
player's strict preference for its own sole survival.

The no-equilibrium certificate is the analytic product obstruction proved in
notes/n-player-nonexistence.md. It checks exact rational continuation data;
it does not infer nonexistence from a finite strategy grid.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import survivor_utilities as games


def _fraction(value):
    return F(str(value)) if isinstance(value, float) else F(value)


def _preference(t):
    t = _fraction(t)
    if not 0 < t < F(1, 2):
        raise ValueError("Require the cyclic secondary payoff to satisfy 0<t<1/2.")
    return t


def strict_top_game(accuracies, t=F(1, 4)):
    """Construct the cyclic truel, or its embedding into a larger game.

    The first three players are A, B, C and keep their cyclic preference
    pattern. Extra players have ordinary sole-survivor utility. The complete
    order is the increasing-index cycle. All utilities of every nonsingleton
    survivor set are zero.
    """
    accuracies = tuple(accuracies)
    if len(accuracies) < 3:
        raise ValueError("Supply at least three players for the cyclic obstruction.")
    t = _preference(t)

    def payoff(player, survivors):
        if len(survivors) != 1:
            return F(0)
        winner = next(iter(survivors))
        if player == winner:
            return F(1)
        if winner < 3 and player < 3 and player == (winner + 1) % 3:
            return t
        return F(0)

    return games.build_game(accuracies, games.utility_table(len(accuracies), payoff))


def truel_stage(game):
    """Return the ABC subgame with its uniquely required fighting duels."""
    lower = {frozenset(pair): {pair[0]: pair[1], pair[1]: pair[0]}
             for pair in combinations(range(3), 2)}
    return games.build_stage(game, "ABC", lower)


@dataclass(frozen=True)
class CyclicObstruction:
    """Exact data proving that the ABC subgame has no stationary MPE."""

    accuracies: tuple[F, ...]
    t: F
    target_gaps: tuple[F, F, F]
    r: tuple[F, F, F]
    a: tuple[F, F, F]
    b: tuple[F, F, F]
    kappa: tuple[F, F, F]

    @property
    def product(self):
        return prod(self.kappa)


def certify_nonexistence(accuracies=("3/4", "4/5", "9/10"), t=F(1, 4)):
    """Certify the cyclic product obstruction, or reject its hypotheses.

    The criterion requires unique cyclic targets, 0<r_i, b_i<r_i<a_i,
    and product((a_i-r_i)/(r_i-b_i))>=1. If these conditions fail, this
    function raises ValueError; it makes no converse existence claim.

    Extra players are allowed: the same ABC physical subgame then rules
    out a complete stationary Markov-perfect equilibrium for the larger game.
    """
    t = _preference(t)
    game = strict_top_game(accuracies, t)
    stage = truel_stage(game)
    targets = tuple((i + 1) % 3 for i in range(3))
    r = tuple(stage.exits[i, targets[i]][i] for i in range(3))
    gaps = tuple(r[i] - stage.exits[i, (i - 1) % 3][i] for i in range(3))
    a = tuple(stage.exits[(i + 1) % 3, targets[(i + 1) % 3]][i]
              for i in range(3))
    b = tuple(stage.exits[(i - 1) % 3, targets[(i - 1) % 3]][i]
              for i in range(3))
    if any(gap <= 0 for gap in gaps):
        raise ValueError("The unique preferred targets are not the required cyclic ones.")
    if any(not (0 < r[i] and b[i] < r[i] < a[i]) for i in range(3)):
        raise ValueError("The strict cyclic preference inequalities do not hold.")
    kappa = tuple((a[i] - r[i]) / (r[i] - b[i]) for i in range(3))
    certificate = CyclicObstruction(game.p, t, gaps, r, a, b, kappa)
    if certificate.product < 1:
        raise ValueError("The product obstruction is below one; this certificate is inconclusive.")
    return certificate


@dataclass(frozen=True)
class SymmetricClassification:
    """Complete classification of the equal-accuracy cyclic family.

    regime is 'full', 'mixed', or 'none'. In the first two cases, shooting
    is the common firing probability and profile is the complete stationary
    equilibrium, including every duel. When regime='none', both are None.
    """

    p: F
    t: F
    regime: str
    shooting: F | None
    profile: dict | None


def symmetric_equilibrium(p, t=F(1, 4)):
    """Classify exactly without approximating either accuracy threshold.

    Full shooting occurs when
      (1-t)*p**2 - (3-t)*p + (1+t) >= 0.
    Above that lower threshold, positive mixed shooting occurs precisely
    when (2-t)*p < 1+t. Equality at the upper threshold already means
    nonexistence, because the putative firing probability is zero.
    """
    p, t = _fraction(p), _preference(t)
    if not 0 < p <= 1:
        raise ValueError("Require 0<p<=1.")
    lower_sign = (1 - t) * p * p - (3 - t) * p + (1 + t)
    if lower_sign >= 0:
        regime, shooting = "full", F(1)
    elif (2 - t) * p < 1 + t:
        regime = "mixed"
        shooting = (1 + t - (2 - t) * p) / (p * (1 - (1 - t) * p))
    else:
        return SymmetricClassification(p, t, "none", None, None)
    profile = {frozenset(pair): {pair[0]: pair[1], pair[1]: pair[0]}
               for pair in combinations(range(3), 2)}
    profile[frozenset(range(3))] = {
        i: {None: 1 - shooting, (i + 1) % 3: shooting} for i in range(3)
    }
    return SymmetricClassification(p, t, regime, shooting, profile)


def main():
    certificate = certify_nonexistence()
    print("Strict-top, zero-draw stationary nonexistence certificate")
    print("Accuracies:", ", ".join(map(str, certificate.accuracies)))
    print("Secondary payoff:", certificate.t)
    print("Unique targets: A->B, B->C, C->A")
    for i, label in enumerate("ABC"):
        print(f"{label}: r={certificate.r[i]}, a={certificate.a[i]}, "
              f"b={certificate.b[i]}, kappa={certificate.kappa[i]}")
    print("Product kappa:", certificate.product, ">= 1")
    print("No stationary Markov-perfect equilibrium, including mixtures.")
    for p in (F(1, 2), F(2, 3), F(5, 7), F(1)):
        result = symmetric_equilibrium(p)
        print(f"Equal accuracy p={p}: {result.regime}"
              + (f", shooting={result.shooting}" if result.shooting is not None else ""))


if __name__ == "__main__":
    main()

