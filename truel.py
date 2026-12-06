"""Exact stationary solver for the fixed-cycle, sole-survivor truel.

Accuracies are positive and at most one. Sole survival has payoff one; every
other final outcome, including infinite coexistence, has payoff zero.
All duel continuations use their unique
stationary equilibrium: both survivors shoot. The initial three-player state
has one decision per player, so complete pure stationary deviations suffice
to verify a stationary candidate; this is not a one-action deviation test.

Example: python truel.py 3/10 1 1/2 --order ABC
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product

PLAYERS = range(3)
LABELS = "ABC"
ACTIONS = tuple((None,) + tuple(j for j in PLAYERS if j != i) for i in PLAYERS)
PURE_PROFILES = tuple(product(*ACTIONS))


def _fraction(value):
    # Decimal command-line input and ordinary Python floats retain their
    # displayed decimal value, rather than a binary floating-point expansion.
    return F(str(value)) if isinstance(value, float) else F(value)


def _parameters(p):
    p = tuple(_fraction(x) for x in p)
    if len(p) != 3 or any(x <= 0 or x > 1 for x in p):
        raise ValueError("Supply three accuracies in (0, 1].")
    return p


def _order(order):
    if isinstance(order, str):
        order = tuple(LABELS.index(x) for x in order.upper())
    else:
        order = tuple(order)
    if len(order) != 3 or set(order) != set(PLAYERS):
        raise ValueError("The order must be a permutation of ABC or (0, 1, 2).")
    return order


def _action(action):
    if action is None or action == "pass":
        return None
    if isinstance(action, str) and action.upper() in tuple(LABELS):
        return LABELS.index(action.upper())
    if isinstance(action, int) and action in PLAYERS:
        return action
    raise ValueError(f"Invalid target: {action!r}")


def _row(player, strategy):
    distribution = strategy if isinstance(strategy, Mapping) else {strategy: F(1)}
    probabilities = {action: F(0) for action in ACTIONS[player]}
    for target, probability in distribution.items():
        target, probability = _action(target), _fraction(probability)
        if target == player or probability < 0:
            raise ValueError("Self-targeting and negative probabilities are not allowed.")
        probabilities[target] += probability
    if sum(probabilities.values()) != 1:
        raise ValueError("Each player's action probabilities must sum exactly to one.")
    return tuple(probabilities[action] for action in ACTIONS[player])


def _profile(profile):
    if len(profile) != 3:
        raise ValueError("A profile must specify one strategy for A, B, and C.")
    return tuple(_row(i, strategy) for i, strategy in enumerate(profile))


def _duel_exit(p, shooter, target):
    """Payoff vector conditional on shooter eliminating target; survivor acts next."""
    survivor = next(j for j in PLAYERS if j not in (shooter, target))
    denominator = p[shooter] + p[survivor] - p[shooter] * p[survivor]
    result = [F(0)] * 3
    result[shooter] = (1 - p[survivor]) * p[shooter] / denominator
    result[survivor] = p[survivor] / denominator
    return tuple(result)


def _evaluate(p, profile, order):
    misses, rewards = [], []
    for shooter in PLAYERS:
        reward = [F(0)] * 3
        hit_probability = F(0)
        for target, mass in zip(ACTIONS[shooter], profile[shooter]):
            if target is not None:
                hit = p[shooter] * mass
                hit_probability += hit
                outcome = _duel_exit(p, shooter, target)
                reward = [old + hit * value for old, value in zip(reward, outcome)]
        misses.append(1 - hit_probability)
        rewards.append(reward)
    denominator = 1 - misses[0] * misses[1] * misses[2]
    if denominator == 0:
        # Actual payoff on the nonabsorbing all-pass class, not a free Bellman value.
        return ((F(0),) * 3,) * 3
    result = [None] * 3
    for offset, start in enumerate(order):
        prefix, payoff = F(1), [F(0)] * 3
        for step in range(3):
            shooter = order[(offset + step) % 3]
            payoff = [old + prefix * r for old, r in zip(payoff, rewards[shooter])]
            prefix *= misses[shooter]
        result[start] = tuple(value / denominator for value in payoff)
    return tuple(result)


def evaluate(p, profile, order="ABC"):
    """Return winning vectors indexed by next player A, B, C.

    A pure strategy is None (pass), an integer target 0/1/2, or its letter.
    A randomized strategy is a mapping, for example {None: '1/2', 'C': '1/2'}.
    The three profile entries and payoff coordinates are always in A/B/C order;
    `order` specifies the cyclic firing order, with its first entry the start.
    """
    return _evaluate(_parameters(p), _profile(profile), _order(order))


def is_equilibrium(p, profile, order="ABC"):
    """Verify a stationary profile against complete pure deviations from all states."""
    p, profile, order = _parameters(p), _profile(profile), _order(order)
    values = _evaluate(p, profile, order)
    for player in PLAYERS:
        for action in ACTIONS[player]:
            alternative = profile[:player] + (_row(player, action),) + profile[player + 1:]
            deviating = _evaluate(p, alternative, order)
            if any(deviating[start][player] > values[start][player] for start in PLAYERS):
                return False
    return True


def pure_equilibria(p, order="ABC"):
    """Enumerate all 27 pure profiles and return exactly the stationary equilibria."""
    p, order = _parameters(p), _order(order)
    values = {profile: _evaluate(p, _profile(profile), order) for profile in PURE_PROFILES}
    equilibria = []
    for profile in PURE_PROFILES:
        if all(
            values[profile[:player] + (action,) + profile[player + 1:]][start][player]
            <= values[profile][start][player]
            for player in PLAYERS for action in ACTIONS[player] for start in PLAYERS
        ):
            equilibria.append(profile)
    return tuple(equilibria)


@dataclass(frozen=True)
class DistinctClassification:
    weakest: int
    middle: int
    strongest: int
    orientation: str
    shoot_value: F
    wait_value: F

    @property
    def weak_action(self):
        if self.shoot_value > self.wait_value:
            return "shoot"
        if self.shoot_value < self.wait_value:
            return "pass"
        return "indifferent"

    def profile(self, weak_shoot_probability=None):
        """Construct an equilibrium; at indifference supply any probability in [0,1]."""
        if weak_shoot_probability is None:
            if self.weak_action == "indifferent":
                raise ValueError("Specify the indifferent weakest player's firing probability.")
            weak_shoot_probability = F(self.weak_action == "shoot")
        probability = _fraction(weak_shoot_probability)
        if probability < 0 or probability > 1:
            raise ValueError("A shooting probability must lie in [0,1].")
        if self.weak_action != "indifferent" and probability != F(self.weak_action == "shoot"):
            raise ValueError("That weakest-player probability is not an equilibrium.")
        profile = [None] * 3
        profile[self.middle] = self.strongest
        profile[self.strongest] = self.middle
        profile[self.weakest] = {None: 1 - probability, self.strongest: probability}
        return tuple(profile)

    @property
    def pure_profiles(self):
        probabilities = (F(0), F(1)) if self.weak_action == "indifferent" else (
            F(self.weak_action == "shoot"),)
        result = []
        for probability in probabilities:
            profile = [None] * 3
            profile[self.middle] = self.strongest
            profile[self.strongest] = self.middle
            profile[self.weakest] = self.strongest if probability else None
            result.append(tuple(profile))
        return tuple(result)


def distinct_classification(p, order="ABC"):
    """Closed classification for distinct accuracies, including indifference mixtures."""
    p, order = _parameters(p), _order(order)
    if len(set(p)) != 3:
        raise ValueError("The closed classification requires three distinct accuracies.")
    weak, middle, strong = sorted(PLAYERS, key=lambda i: p[i])
    a, b, c = p[weak], p[middle], p[strong]
    dab, dac, dbc = a + b - a * b, a + c - a * c, b + c - b * c
    shoot = a * (1 - b) / dab
    following = order[(order.index(weak) + 1) % 3]
    if following == middle:
        orientation = "weak-middle-strong"
        wait = (b * a / dab + (1 - b) * c * a / dac) / dbc
    else:
        orientation = "weak-strong-middle"
        wait = (c * a / dac + (1 - c) * b * a / dab) / dbc
    return DistinctClassification(weak, middle, strong, orientation, shoot, wait)


def _show_values(p, profile, order):
    values = evaluate(p, profile, order)
    for start in order:
        print(f"  {LABELS[start]} to move: ({', '.join(map(str, values[start]))})")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p_A", help="A's accuracy, e.g. 3/10 or 0.3")
    parser.add_argument("p_B", help="B's accuracy")
    parser.add_argument("p_C", help="C's accuracy")
    parser.add_argument("--order", default="ABC", help="Firing order, e.g. ABC or ACB")
    parser.add_argument("--weak-shoot", help="Select an exact weakest-player probability at indifference")
    args = parser.parse_args(argv)
    try:
        p, order = _parameters((args.p_A, args.p_B, args.p_C)), _order(args.order)
        classification = distinct_classification(p, order) if len(set(p)) == 3 else None
        if args.weak_shoot is not None:
            if classification is None:
                raise ValueError("--weak-shoot requires distinct accuracies.")
            selected = classification.profile(args.weak_shoot)
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print("Accuracies: " + ", ".join(f"{name}={value}" for name, value in zip(LABELS, p)))
    print("Cycle: " + " -> ".join(LABELS[i] for i in order) + f"; first shooter {LABELS[order[0]]}.")
    if classification is not None:
        print(f"Weakest player: {LABELS[classification.weakest]}; {classification.orientation}.")
        print(f"Weakest continuation after a successful shot: {classification.shoot_value}.")
        print(f"Weakest payoff from waiting: {classification.wait_value}.")
        if classification.weak_action == "indifferent":
            print("Weakest player is indifferent: every stationary shooting probability in [0,1] is an equilibrium.")
        else:
            print(f"Weakest equilibrium action: {classification.weak_action}.")
    else:
        print("Tied accuracies: the listing below exhausts pure stationary equilibria; it does not list all stationary mixtures.")
    equilibria = pure_equilibria(p, order)
    print(f"Pure stationary equilibria: {len(equilibria)}")
    for number, profile in enumerate(equilibria, 1):
        actions = ", ".join(f"{LABELS[i]}: {'pass' if target is None else 'shoot ' + LABELS[target]}"
                            for i, target in enumerate(profile))
        print(f"{number}. {actions}")
        _show_values(p, profile, order)
    if args.weak_shoot is not None:
        print(f"Selected weakest shooting probability: {_fraction(args.weak_shoot)}")
        _show_values(p, selected, order)


if __name__ == "__main__":
    main()
