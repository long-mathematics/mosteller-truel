"""Exact stationary truels with a common utility for coexistence.

Sole survival has utility 1, death has utility 0, and survival with another
player has utility ``coexistence`` in [0, 1]. A peaceful duel means both
survivors always pass; every other duel has both always shoot. Peaceful duels
are equilibrium continuations only when coexistence is 1.

The public candidate evaluator and verifier allow tied positive accuracies.
The independent closed endpoint classification requires distinct accuracies.
Strategies depend only on the survivor set and the next shooter.

Examples:
    python coexistence.py 3/10 1 1/2 --coexistence 7/10
    python coexistence.py 1/4 1/2 3/4 --coexistence 1 --peaceful AB,AC
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations

import truel

PAIRS = tuple(combinations(truel.PLAYERS, 2))


def _coexistence(value):
    value = truel._fraction(value)
    if not 0 <= value <= 1:
        raise ValueError("The coexistence utility must lie in [0, 1].")
    return value


def _peaceful_pairs(pairs):
    """Canonicalize pair labels such as 'AB,AC' or iterables of index pairs."""
    if pairs is None:
        return ()
    if isinstance(pairs, str):
        pairs = () if pairs.strip().lower() == "none" else pairs.replace(",", " ").split()
    else:
        pairs = tuple(pairs)
        if len(pairs) == 2 and all(isinstance(x, int) for x in pairs):
            pairs = (pairs,)
    result = set()
    for pair in pairs:
        if isinstance(pair, str):
            pair = tuple(truel.LABELS.index(x) for x in pair.upper())
        else:
            pair = tuple(pair)
        if len(pair) != 2 or len(set(pair)) != 2 or any(i not in truel.PLAYERS for i in pair):
            raise ValueError("A peaceful pair must contain two different players from A, B, C.")
        result.add(tuple(sorted(pair)))
    return tuple(sorted(result))


def _duel_exit(p, shooter, target, coexistence, peaceful_pairs):
    survivor = next(i for i in truel.PLAYERS if i not in (shooter, target))
    result = [F(0)] * 3
    if tuple(sorted((shooter, survivor))) in peaceful_pairs:
        result[shooter] = result[survivor] = coexistence
    else:
        denominator = p[shooter] + p[survivor] - p[shooter] * p[survivor]
        result[shooter] = p[shooter] * (1 - p[survivor]) / denominator
        result[survivor] = p[survivor] / denominator
    return tuple(result)


def _evaluate(p, profile, coexistence, peaceful_pairs, order):
    misses, rewards = [], []
    for shooter in truel.PLAYERS:
        row = [F(0)] * 3
        hit_probability = F(0)
        for target, mass in zip(truel.ACTIONS[shooter], profile[shooter]):
            if target is None:
                continue
            hit = p[shooter] * mass
            hit_probability += hit
            exit_value = _duel_exit(p, shooter, target, coexistence, peaceful_pairs)
            row = [old + hit * value for old, value in zip(row, exit_value)]
        misses.append(1 - hit_probability)
        rewards.append(row)
    denominator = 1 - misses[0] * misses[1] * misses[2]
    if denominator == 0:
        # All three pass forever. The actual utility is prescribed, not a
        # freely chosen solution of the singular Bellman equations.
        return ((coexistence,) * 3,) * 3
    result = [None] * 3
    for offset, start in enumerate(order):
        prefix, payoff = F(1), [F(0)] * 3
        for step in range(3):
            shooter = order[(offset + step) % 3]
            payoff = [old + prefix * value for old, value in zip(payoff, rewards[shooter])]
            prefix *= misses[shooter]
        result[start] = tuple(value / denominator for value in payoff)
    return tuple(result)


def evaluate(p, profile, coexistence=0, peaceful_pairs=(), order="ABC"):
    """Return expected utility vectors indexed by next shooter A, B, C.

    Profile syntax is the same as ``truel.evaluate``: an action is None/pass,
    a target index or letter, or a probability mapping over those actions.
    Payoff coordinates always have A/B/C order. Peaceful pairs can be supplied
    as 'AB,AC', ['AB', 'AC'], or ((0, 1), (0, 2)).

    This evaluates the prescribed profile even if its duel choices are not
    equilibria. Use ``is_equilibrium`` to verify the complete strategy.
    """
    return _evaluate(truel._parameters(p), truel._profile(profile),
                     _coexistence(coexistence), _peaceful_pairs(peaceful_pairs),
                     truel._order(order))


def is_equilibrium(p, profile, coexistence=0, peaceful_pairs=(), order="ABC"):
    """Verify every duel and every complete pure deviation from all turn states.

    Complete stationary deviations include passing forever, so this test does
    not rely on a one-action deviation principle at a nonabsorbing profile.
    They suffice against arbitrary unilateral behavioral deviations: if an
    opponent is active, a first elimination is forced almost surely; if both
    opponents pass, either passing forever or repeatedly choosing one target
    attains the optimal value. The selected valid duel continuations are also
    optimal against arbitrary unilateral deviations.
    """
    p, profile, order = truel._parameters(p), truel._profile(profile), truel._order(order)
    coexistence, peaceful_pairs = _coexistence(coexistence), _peaceful_pairs(peaceful_pairs)
    if peaceful_pairs and coexistence < 1:
        return False
    values = _evaluate(p, profile, coexistence, peaceful_pairs, order)
    for player in truel.PLAYERS:
        for action in truel.ACTIONS[player]:
            alternative = profile[:player] + (truel._row(player, action),) + profile[player + 1:]
            deviating = _evaluate(p, alternative, coexistence, peaceful_pairs, order)
            if any(deviating[start][player] > values[start][player] for start in truel.PLAYERS):
                return False
    return True


@dataclass(frozen=True)
class PureEquilibrium:
    """A complete pure stationary equilibrium, including its duel selections."""

    profile: tuple[int | None, int | None, int | None]
    peaceful_pairs: tuple[tuple[int, int], ...]
    values: tuple[tuple[F, F, F], tuple[F, F, F], tuple[F, F, F]]


def pure_equilibria(p, coexistence=0, peaceful_pairs=None, order="ABC"):
    """Return all pure stationary equilibria as ``PureEquilibrium`` records.

    With peaceful_pairs=None, enumerate every valid duel selection: only
    mutual shooting below utility 1, and all eight selections at utility 1.
    Supplying a pair collection instead fixes those peaceful duels. Distinct
    records can have identical all-three-alive policies but different duels.
    """
    p, coexistence, order = truel._parameters(p), _coexistence(coexistence), truel._order(order)
    if peaceful_pairs is None:
        selections = [()]
        if coexistence == 1:
            selections = [tuple(pair for bit, pair in enumerate(PAIRS) if mask & (1 << bit))
                          for mask in range(8)]
    else:
        selections = [_peaceful_pairs(peaceful_pairs)]
    result = []
    for peaceful in selections:
        if peaceful and coexistence < 1:
            continue
        values = {profile: _evaluate(p, truel._profile(profile), coexistence, peaceful, order)
                  for profile in truel.PURE_PROFILES}
        for profile in truel.PURE_PROFILES:
            if all(values[profile[:player] + (action,) + profile[player + 1:]][start][player]
                   <= values[profile][start][player]
                   for player in truel.PLAYERS for action in truel.ACTIONS[player]
                   for start in truel.PLAYERS):
                result.append(PureEquilibrium(profile, peaceful, values[profile]))
    return tuple(result)


def endpoint_equilibrium_by_structure(p, profile, peaceful_pairs=(), order="ABC"):
    """Apply the complete lambda=1 classification for distinct accuracies.

    This predicate independently uses the closed classification rather than
    evaluating deviating profiles. With two or three peaceful pairs, an aimed
    shot must leave a peaceful pair. A player who sometimes passes must have
    zero risk of being the first victim before its next turn. The exact risk
    numerator includes the order-dependent exceptions for a perfect shooter.
    """
    p, profile, order = truel._parameters(p), truel._profile(profile), truel._order(order)
    peaceful_pairs = _peaceful_pairs(peaceful_pairs)
    if len(set(p)) != 3:
        raise ValueError("The closed endpoint classification requires distinct accuracies.")

    def mass(player, action):
        return profile[player][truel.ACTIONS[player].index(action)]

    firing = tuple(1 - mass(i, None) for i in truel.PLAYERS)
    if not any(firing):
        return True
    if not peaceful_pairs:
        classification = truel.distinct_classification(p, order)
        weak, middle, strong = classification.weakest, classification.middle, classification.strongest
        if mass(middle, strong) != 1 or mass(strong, middle) != 1 or mass(weak, middle):
            return False
        shoot = mass(weak, strong)
        return (classification.weak_action == "indifferent"
                or shoot == F(classification.weak_action == "shoot"))
    if len(peaceful_pairs) == 1:
        weak_partner, strong_partner = sorted(peaceful_pairs[0], key=lambda i: p[i])
        outsider = next(i for i in truel.PLAYERS if i not in peaceful_pairs[0])
        if mass(strong_partner, outsider) != 1 or mass(outsider, strong_partner) != 1:
            return False
        if mass(weak_partner, strong_partner):
            return False
        guarded = (p[strong_partner] == 1
                   and order[(order.index(weak_partner) + 1) % 3] == strong_partner)
        return guarded or mass(weak_partner, outsider) == 1
    for shooter in truel.PLAYERS:
        for target in truel.PLAYERS:
            if target != shooter and mass(shooter, target):
                survivor = next(i for i in truel.PLAYERS if i not in (shooter, target))
                if tuple(sorted((shooter, survivor))) not in peaceful_pairs:
                    return False
        if mass(shooter, None):
            offset = order.index(shooter)
            following, last = order[(offset + 1) % 3], order[(offset + 2) % 3]
            risk = (p[following] * mass(following, shooter)
                    + (1 - p[following] * firing[following]) * p[last] * mass(last, shooter))
            if risk:
                return False
    return True


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p_A")
    parser.add_argument("p_B")
    parser.add_argument("p_C")
    parser.add_argument("--coexistence", default="0", help="Common coexistence utility in [0,1].")
    parser.add_argument("--order", default="ABC", help="Cyclic order; first letter is the initial shooter.")
    parser.add_argument("--peaceful", default=None,
                        help="Fix peaceful duels, e.g. AB,AC or none; omit to enumerate all valid choices.")
    args = parser.parse_args(argv)
    try:
        p = truel._parameters((args.p_A, args.p_B, args.p_C))
        coexistence, order = _coexistence(args.coexistence), truel._order(args.order)
        equilibria = pure_equilibria(p, coexistence, args.peaceful, order)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(f"Coexistence utility: {coexistence}; initial shooter: {truel.LABELS[order[0]]}.")
    print(f"Pure stationary equilibria: {len(equilibria)}.")
    for eq in equilibria:
        peaceful = ",".join("".join(truel.LABELS[i] for i in pair) for pair in eq.peaceful_pairs) or "none"
        actions = "; ".join(f"{truel.LABELS[i]}: " + ("pass" if target is None else f"shoot {truel.LABELS[target]}")
                            for i, target in enumerate(eq.profile))
        values = ", ".join(map(str, eq.values[order[0]]))
        print(f"  Peaceful duels {peaceful}; {actions}; initial utilities ({values}).")


if __name__ == "__main__":
    main()
