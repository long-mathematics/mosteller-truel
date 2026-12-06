"""Exact utility regions for fixed stationary elimination-game strategies.

For fixed accuracies, cyclic order, and a complete stationary profile, the
utilities that make that profile Markov-perfect form a closed convex
polyhedral cone. Each inequality compares eventual-survivor distributions
under the profile and one permanent pure deviation at one survivor set.
The comparison is made at the deviator's own turn. Lower-subgame checks
then make these finitely many inequalities sufficient against arbitrary
unilateral deviations, including history-dependent ones.

The game argument supplies physical rules; its utilities do not affect the
returned region. Rational rules and profile probabilities give exact rational
coefficients. No optimization or symbolic-algebra dependency is required.

Example::

    import survivor_utilities as games
    game = games.build_game(("1/3", "2/3"), {
        "A": (1, 0), "B": (0, 1), "AB": (0, 0),
    })
    region = utility_region(game, {"AB": ("B", "A")})
    assert region.contains(game.utilities)
    assert len(region.inequalities) == 4

Rows may be redundant or identically zero. They are retained to identify
every checked player, survivor set, and permanent action without an opaque
polyhedral-redundancy step. For four players there are exactly 76 rows.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F

import survivor_utilities as games


def _utilities(table, count):
    if isinstance(table, games.Game):
        if len(table.p) != count:
            raise ValueError("The utility table has a different player count.")
        table = table.utilities
    # Reuse the core's full table validation and accepted player/subset syntax.
    # Physical parameters here are irrelevant; only the validated table is used.
    return games.build_game((F(1),) * count, table).utilities


@dataclass(frozen=True)
class PreferenceInequality:
    """A linear inequality sum_T coefficients[T] * utility[T][player] >= 0.

    ``action=None`` means passing at every visit to this survivor set; an
    integer target means repeatedly shooting that player until first exit.
    After exit, the original lower-state profile is followed. Coefficients
    sum to zero, so adding a constant to one player's entire utility table
    leaves the inequality unchanged.
    """

    player: int
    survivors: frozenset[int]
    action: int | None
    coefficients: dict[frozenset[int], F]
    player_count: int

    def _value(self, table):
        return sum((coefficient * table[outcome][self.player]
                    for outcome, coefficient in self.coefficients.items()), F(0))

    def value(self, utility_table):
        """Return the exact original-minus-deviation utility margin.

        Accepts either a core ``Game`` or any complete utility table accepted
        by ``survivor_utilities.build_game``.
        """
        return self._value(_utilities(utility_table, self.player_count))

    def holds(self, utility_table):
        """Return whether this inequality holds, retaining equality boundaries."""
        return self.value(utility_table) >= 0


@dataclass(frozen=True)
class UtilityRegion:
    """A complete finite intersection of exact utility halfspaces."""

    player_count: int
    inequalities: tuple[PreferenceInequality, ...]

    def violations(self, utility_table):
        """Return all inequalities violated by a complete proposed utility table."""
        table = _utilities(utility_table, self.player_count)
        return tuple(row for row in self.inequalities if row._value(table) < 0)

    def contains(self, utility_table):
        """Whether the fixed profile is an MPE for these utilities."""
        return not self.violations(utility_table)


def utility_region(game, profile):
    """Compute every utility table supporting a fixed complete stationary profile.

    The result contains ``sum_{m=2}^n binomial(n,m)*m*m`` inequalities. All
    eventual survivor sets, including infinite coexistence outcomes and sets
    not containing the affected player, can appear in a coefficient row.

    A deviation changes only one player's strategy at one survivor set, at
    every future visit to that set. It is not a one-shot deviation. This is
    why a profitable switch by the sole active shooter to passing forever
    is included automatically.
    """
    count = len(game.p)
    subsets = games._subsets(game.players, minimum_size=2)
    canonical = games._profile(profile, count, subsets)
    behavioral = {
        survivors: {
            player: dict(zip(games._actions(survivors, player), probabilities))
            for player, probabilities in rows.items()
        }
        for survivors, rows in canonical.items()
    }
    original = games.outcome_probabilities(game, behavioral)
    inequalities = []
    for survivors in subsets:
        for player in sorted(survivors):
            before = original[survivors, player]
            for action in games._actions(survivors, player):
                modified = dict(behavioral)
                modified[survivors] = dict(behavioral[survivors])
                modified[survivors][player] = action
                after = games.outcome_probabilities(game, modified)[survivors, player]
                coefficients = {
                    outcome: before.get(outcome, F(0)) - after.get(outcome, F(0))
                    for outcome in before.keys() | after.keys()
                    if before.get(outcome, F(0)) != after.get(outcome, F(0))
                }
                inequalities.append(PreferenceInequality(
                    player, survivors, action, coefficients, count))
    return UtilityRegion(count, tuple(inequalities))
