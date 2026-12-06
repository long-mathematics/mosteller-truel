"""Exact stationary four-player elimination games with sole-survivor utility.

Accuracies are positive and pairwise distinct. The cyclic order skips eliminated
players. Sole survival pays one; every other outcome, including infinite play
with multiple survivors, pays zero. All duel and truel continuations must be
equilibria. Indifferent truel continuations are explicit parameters.

The standard-library API evaluates mixtures, verifies complete equilibria,
enumerates every pure equilibrium including lower-state selections, and exports
the complete mixed-equilibrium classification as 81 families of polytopes in
first-cycle elimination masses, parametrized by the cycle-failure probability Q.
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import prod

import truel

PLAYERS = range(4)
LABELS = "ABCD"
ACTIONS = tuple((None,) + tuple(j for j in PLAYERS if j != i) for i in PLAYERS)
PURE_PROFILES = tuple(product(*ACTIONS))
STATUSES = tuple(product("PFI", repeat=4))


def _parameters(p):
    p = tuple(truel._fraction(x) for x in p)
    if len(p) != 4 or any(x <= 0 or x > 1 for x in p):
        raise ValueError("Supply four accuracies in (0, 1].")
    if len(set(p)) != 4:
        raise ValueError("The four-player classification requires distinct accuracies.")
    return p


def _player(value):
    if isinstance(value, str) and len(value) == 1 and value.upper() in LABELS:
        return LABELS.index(value.upper())
    if isinstance(value, int) and value in PLAYERS:
        return value
    raise ValueError(f"Invalid player: {value!r}")


def _order(order):
    order = tuple(_player(i) for i in order)
    if len(order) != 4 or set(order) != set(PLAYERS):
        raise ValueError("The cyclic order must be a permutation of ABCD.")
    return order


def _probability(value):
    value = truel._fraction(value)
    if not 0 <= value <= 1:
        raise ValueError("A probability must lie in [0, 1].")
    return value


def _action(value):
    return None if value is None or value == "pass" else _player(value)


def _row(player, strategy):
    distribution = strategy if isinstance(strategy, Mapping) else {strategy: F(1)}
    masses = {action: F(0) for action in ACTIONS[player]}
    for action, mass in distribution.items():
        action, mass = _action(action), truel._fraction(mass)
        if action == player or mass < 0:
            raise ValueError("Self-targeting and negative probabilities are not allowed.")
        masses[action] += mass
    if sum(masses.values()) != 1:
        raise ValueError("Each action distribution must sum exactly to one.")
    return tuple(masses[action] for action in ACTIONS[player])


def _profile(profile):
    if len(profile) != 4:
        raise ValueError("Supply one strategy for each of A, B, C, D.")
    return tuple(_row(i, strategy) for i, strategy in enumerate(profile))


def _selection(mapping):
    return {} if mapping is None else {_player(i): _probability(v) for i, v in mapping.items()}


@dataclass(frozen=True)
class TripleFamily:
    """One lower-state family; value coordinates and rows use survivors order."""

    missing: int
    survivors: tuple[int, int, int]
    order: tuple[int, int, int]
    classification: truel.DistinctClassification
    values_pass: tuple
    values_shoot: tuple
    denominator_pass: F
    denominator_shoot: F

    @property
    def weak(self):
        return self.survivors[self.classification.weakest]

    @property
    def indifferent(self):
        return self.classification.weak_action == "indifferent"

    def interpolation_from_shoot(self, probability):
        probability = _probability(probability)
        denominator = self.denominator_pass + probability * (
            self.denominator_shoot - self.denominator_pass)
        return probability * self.denominator_shoot / denominator

    def shoot_from_interpolation(self, eta):
        eta = _probability(eta)
        return eta * self.denominator_pass / (
            self.denominator_shoot - eta * (self.denominator_shoot - self.denominator_pass))

    def interpolated_values(self, eta):
        eta = _probability(eta)
        return tuple(tuple((1 - eta) * a + eta * b for a, b in zip(left, right))
                     for left, right in zip(self.values_pass, self.values_shoot))


@dataclass(frozen=True)
class TripleContinuation:
    family: TripleFamily
    weak_shoot: F
    interpolation: F
    profile: tuple
    values: tuple


@dataclass(frozen=True)
class Game:
    p: tuple[F, F, F, F]
    order: tuple[int, int, int, int]
    continuations: tuple[TripleContinuation, ...]
    exits: dict[tuple[int, int], tuple[F, F, F, F]]


def continuation_families(p, order="ABCD"):
    """Return four exact truel families, indexed by the excluded player."""
    p, order = _parameters(p), _order(order)
    families = []
    for missing in PLAYERS:
        survivors = tuple(i for i in PLAYERS if i != missing)
        local_order = tuple(survivors.index(i) for i in order if i != missing)
        par = tuple(p[i] for i in survivors)
        classification = truel.distinct_classification(par, local_order)
        weak, middle, strong = (classification.weakest, classification.middle,
                                classification.strongest)
        endpoints = []
        for probability in (F(0), F(1)):
            profile = [None] * 3
            profile[middle], profile[strong] = strong, middle
            profile[weak] = {None: 1 - probability, strong: probability}
            endpoints.append(truel.evaluate(par, profile, local_order))
        a, b, c = par[weak], par[middle], par[strong]
        denominator = b + c - b * c
        families.append(TripleFamily(missing, survivors, local_order, classification,
                                     endpoints[0], endpoints[1], denominator,
                                     denominator + a * (1 - b) * (1 - c)))
    return tuple(families)


def build_game(p, order="ABCD", weak_shoot=None, weak_interpolation=None):
    """Select valid truel continuations explicitly, then compute hit exits.

    Selection keys name the excluded player: weak_shoot={"D": "1/2"} selects
    the weakest player's firing probability in the ABC truel. Alternatively,
    weak_interpolation uses the common affine interpolation of its two pure
    endpoint value arrays. Every indifferent truel requires a supplied choice.
    """
    p, order = _parameters(p), _order(order)
    if weak_shoot is not None and weak_interpolation is not None:
        raise ValueError("Specify firing probabilities or interpolation parameters, not both.")
    shooting, interpolation = _selection(weak_shoot), _selection(weak_interpolation)
    continuations = []
    for family in continuation_families(p, order):
        missing = family.missing
        if missing in shooting:
            probability = shooting[missing]
        elif missing in interpolation:
            probability = family.shoot_from_interpolation(interpolation[missing])
        elif family.indifferent:
            raise ValueError(f"Select the indifferent truel excluding {LABELS[missing]}.")
        else:
            probability = F(family.classification.weak_action == "shoot")
        profile = family.classification.profile(probability)
        eta = family.interpolation_from_shoot(probability)
        values = family.interpolated_values(eta)
        continuations.append(TripleContinuation(family, probability, eta, profile, values))
    exits = {}
    for shooter in PLAYERS:
        for victim in PLAYERS:
            if shooter == victim:
                continue
            continuation = continuations[victim]
            survivors = continuation.family.survivors
            offset = order.index(shooter)
            next_player = order[(offset + 1) % 4]
            if next_player == victim:
                next_player = order[(offset + 2) % 4]
            row = continuation.values[survivors.index(next_player)]
            exits[shooter, victim] = tuple(
                row[survivors.index(i)] if i in survivors else F(0) for i in PLAYERS)
    return Game(p, order, tuple(continuations), exits)


def best_targets(game):
    """Return every maximizing successful-hit target for each shooter."""
    result = []
    for i in PLAYERS:
        value = max(game.exits[i, j][i] for j in PLAYERS if j != i)
        result.append(tuple(j for j in PLAYERS if j != i and game.exits[i, j][i] == value))
    return tuple(result)


def _evaluate(game, profile):
    q, rewards = [], []
    for i in PLAYERS:
        row, total = [F(0)] * 4, F(0)
        for action, mass in zip(ACTIONS[i], profile[i]):
            if action is None:
                continue
            hit = game.p[i] * mass
            total += hit
            row = [old + hit * value for old, value in zip(row, game.exits[i, action])]
        q.append(1 - total)
        rewards.append(tuple(row))
    denominator = 1 - prod(q)
    if denominator == 0:
        return ((F(0),) * 4,) * 4
    values = [None] * 4
    for offset, start in enumerate(game.order):
        prefix, row = F(1), [F(0)] * 4
        for step in PLAYERS:
            actor = game.order[(offset + step) % 4]
            row = [old + prefix * reward for old, reward in zip(row, rewards[actor])]
            prefix *= q[actor]
        values[start] = tuple(value / denominator for value in row)
    return tuple(values)


def evaluate(game, profile):
    """Return payoff vectors indexed by next shooter, all in A/B/C/D order."""
    return _evaluate(game, _profile(profile))


def action_gaps(game, profile):
    """Return actual value minus each one-action continuation value."""
    values = evaluate(game, profile)
    gaps = {}
    for offset, i in enumerate(game.order):
        following = game.order[(offset + 1) % 4]
        wait = values[following][i]
        gaps[i, None] = values[i][i] - wait
        for j in PLAYERS:
            if j != i:
                gaps[i, j] = values[i][i] - (
                    game.p[i] * game.exits[i, j][i] + (1 - game.p[i]) * wait)
    return gaps


def is_equilibrium(game, profile):
    """Exact certificate, valid against arbitrary unilateral deviations.

    Actual nonnegative values plus every action inequality suffice here:
    infinite coexistence has payoff zero. Lower continuations were verified
    when the Game was constructed.
    """
    return all(gap >= 0 for gap in action_gaps(game, profile).values())


def is_equilibrium_by_complete_deviations(game, profile):
    """Independent test using all complete pure full-state deviations."""
    normalized = _profile(profile)
    values = _evaluate(game, normalized)
    for player in PLAYERS:
        for action in ACTIONS[player]:
            alternative = normalized[:player] + (_row(player, action),) + normalized[player + 1:]
            deviating = _evaluate(game, alternative)
            if any(deviating[start][player] > values[start][player] for start in PLAYERS):
                return False
    return True


@dataclass(frozen=True)
class PureEquilibrium:
    game: Game
    profile: tuple
    values: tuple


def pure_full_equilibria(game):
    """Enumerate all 256 pure four-alive policies for fixed lower equilibria."""
    return tuple(PureEquilibrium(game, profile, evaluate(game, profile))
                 for profile in PURE_PROFILES if is_equilibrium(game, profile))


def pure_equilibria(p, order="ABCD"):
    """Enumerate every complete pure equilibrium, including lower selections."""
    p, order = _parameters(p), _order(order)
    families = continuation_families(p, order)
    choices = tuple((F(0), F(1)) if family.indifferent else
                    (F(family.classification.weak_action == "shoot"),) for family in families)
    result = []
    for probabilities in product(*choices):
        game = build_game(p, order, weak_shoot=dict(enumerate(probabilities)))
        result.extend(pure_full_equilibria(game))
    return tuple(result)


def flow_order(game):
    """Rotate the cycle so a possible unique perfect shooter is last."""
    if F(1) not in game.p:
        return game.order
    perfect = game.p.index(F(1))
    offset = (game.order.index(perfect) + 1) % 4
    return game.order[offset:] + game.order[:offset]


@dataclass(frozen=True)
class FlowPoint:
    Q: F
    order: tuple
    masses: tuple

    def vector(self, variables):
        return tuple(self.masses[i][j] for i, j in variables)


def encode_flow(game, profile):
    """Encode first-cycle elimination masses, before conditioning on a hit."""
    profile = _profile(profile)
    order, prefix = flow_order(game), F(1)
    masses = [[F(0)] * 4 for _ in PLAYERS]
    for i in order:
        total = F(0)
        for target, mass in zip(ACTIONS[i], profile[i]):
            if target is not None:
                masses[i][target] = prefix * game.p[i] * mass
                total += game.p[i] * mass
        prefix *= 1 - total
    return FlowPoint(prefix, order, tuple(tuple(row) for row in masses))


def decode_flow(game, Q, masses):
    """Recover action distributions from a mapping (shooter,target)->mass.

    A four-by-four matrix with zero diagonal is also accepted. The cyclic
    anchor is fixed by flow_order, so all recovery denominators are positive
    even when a perfect shooter fires with probability one.
    """
    Q = _probability(Q)
    if isinstance(masses, Mapping):
        matrix = [[F(0)] * 4 for _ in PLAYERS]
        for (i, j), value in masses.items():
            matrix[_player(i)][_player(j)] = truel._fraction(value)
    else:
        if len(masses) != 4 or any(len(row) != 4 for row in masses):
            raise ValueError("Supply a four-by-four flow matrix.")
        matrix = [list(map(truel._fraction, row)) for row in masses]
    if any(value < 0 for row in matrix for value in row) or any(matrix[i][i] for i in PLAYERS):
        raise ValueError("Flow masses are nonnegative and have zero diagonal.")
    if sum(sum(row) for row in matrix) != 1 - Q:
        raise ValueError("The flow masses must sum to 1-Q.")
    prefix, profile = F(1), [None] * 4
    for i in flow_order(game):
        if prefix <= 0:
            raise ValueError("The chosen flow has a zero recovery denominator.")
        row = {j: matrix[i][j] / (game.p[i] * prefix) for j in PLAYERS if j != i}
        total = sum(row.values())
        if total > 1:
            raise ValueError("The flow exceeds a shooter's accuracy capacity.")
        row[None] = 1 - total
        profile[i] = row
        prefix -= sum(matrix[i])
    return tuple(profile)


@dataclass(frozen=True)
class LinearConstraint:
    coefficients: tuple[F, ...]
    bound: F
    relation: str
    label: str

    def holds(self, point):
        value = sum(a * b for a, b in zip(self.coefficients, point))
        return value == self.bound if self.relation == "eq" else value <= self.bound


@dataclass(frozen=True)
class LinearPolytope:
    Q: F
    order: tuple
    variables: tuple
    status: tuple
    constraints: tuple[LinearConstraint, ...]
    minimum_Q: F

    def contains(self, point):
        if isinstance(point, FlowPoint):
            if point.Q != self.Q or point.order != self.order:
                return False
            allowed = set(self.variables)
            if any(point.masses[i][j] for i in PLAYERS for j in PLAYERS if (i, j) not in allowed):
                return False
            point = point.vector(self.variables)
        point = tuple(map(truel._fraction, point))
        return len(point) == len(self.variables) and all(c.holds(point) for c in self.constraints)


@dataclass(frozen=True)
class ParametricConstraint:
    coefficients: tuple[tuple[F, F], ...]
    bound: tuple[F, F]
    relation: str
    label: str

    def at(self, Q):
        return LinearConstraint(tuple(a + b * Q for a, b in self.coefficients),
                                self.bound[0] + self.bound[1] * Q,
                                self.relation, self.label)


@dataclass(frozen=True)
class FlowTemplate:
    order: tuple
    variables: tuple
    status: tuple
    constraints: tuple[ParametricConstraint, ...]
    minimum_Q: F

    def at(self, Q):
        Q = truel._fraction(Q)
        if not self.minimum_Q <= Q < 1:
            raise ValueError("Require product(1-p_i) <= Q < 1.")
        return LinearPolytope(Q, self.order, self.variables, self.status,
                              tuple(c.at(Q) for c in self.constraints), self.minimum_Q)


def flow_template(game, status):
    """Export one of the 81 closed polyhedral support families.

    status has A/B/C/D entries P (always pass), F (always fire), or I
    (indifferent, with any firing probability). All positive target masses
    use a maximizing successful-hit target. Coefficients and bounds are
    affine in Q, stored as (constant, coefficient_of_Q) Fraction pairs.

    Every point in every valid fixed-Q fiber is an equilibrium, and every
    non-all-pass equilibrium belongs to at least one such fiber. The
    positive-distinct model has no all-pass equilibrium.
    """
    status = tuple(str(value).upper() for value in status)
    if len(status) != 4 or any(value not in "PFI" or len(value) != 1 for value in status):
        raise ValueError("Supply four support labels P, F, or I in A/B/C/D order.")
    targets = best_targets(game)
    order = flow_order(game)
    variables = tuple((i, j) for i in order for j in targets[i])
    n = len(variables)
    constraints = []

    def add(coefficients, bound, relation, label):
        constraints.append(ParametricConstraint(tuple(coefficients), bound, relation, label))

    zero = (F(0), F(0))
    for column, (i, j) in enumerate(variables):
        row = [zero] * n
        row[column] = (F(-1), F(0))
        add(row, zero, "le", f"nonnegative {LABELS[i]}->{LABELS[j]}")
    add([(F(1), F(0))] * n, (F(1), F(-1)), "eq", "total first-cycle elimination")
    ranks = {i: order.index(i) for i in PLAYERS}
    for i in PLAYERS:
        capacity = [(F(1) if actor == i else game.p[i] if ranks[actor] < ranks[i] else F(0), F(0))
                    for actor, _ in variables]
        add(capacity, (game.p[i], F(0)), "le", f"{LABELS[i]} accuracy capacity")
        if status[i] == "P":
            add([(F(actor == i), F(0)) for actor, _ in variables],
                zero, "eq", f"{LABELS[i]} passes")
        elif status[i] == "F":
            add(capacity, (game.p[i], F(0)), "eq", f"{LABELS[i]} fires")
        own = game.exits[i, targets[i][0]][i]
        response = []
        for actor, victim in variables:
            difference = game.exits[actor, victim][i] - own
            if actor == i:
                coefficient = zero
            elif ranks[actor] > ranks[i] or ranks[i] == 3:
                coefficient = (difference, F(0))
            else:
                coefficient = (F(0), difference)
            response.append(coefficient)
        if status[i] == "P":
            response = [(-a, -b) for a, b in response]
        add(response, zero, "eq" if status[i] == "I" else "le",
            f"{LABELS[i]} best response")
    return FlowTemplate(order, variables, status, tuple(constraints), prod(1 - p for p in game.p))


def _assignments(value):
    if value is None:
        return None
    return {_player(key.strip()): _probability(probability.strip())
            for key, probability in (entry.split("=") for entry in value.split(","))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for label in LABELS:
        parser.add_argument(f"p_{label}")
    parser.add_argument("--order", default="ABCD")
    parser.add_argument("--weak-shoot", help="Truel choices by excluded player, e.g. D=1/2.")
    parser.add_argument("--weak-interpolation", help="Affine truel value choices, e.g. D=1/2.")
    parser.add_argument("--profile", help="Four targets/pass in A/B/C/D order, e.g. D,A,D,C.")
    parser.add_argument("--mix", help="Firing probabilities for chosen targets, e.g. A=1/2,D=1/3.")
    args = parser.parse_args(argv)
    try:
        p, order = _parameters(tuple(getattr(args, f"p_{label}") for label in LABELS)), _order(args.order)
        shooting, interpolation = _assignments(args.weak_shoot), _assignments(args.weak_interpolation)
        if args.profile is not None or args.mix is not None:
            game = build_game(p, order, shooting, interpolation)
            if args.profile is None:
                targets = best_targets(game)
                if any(len(row) != 1 for row in targets):
                    raise ValueError("Target ties require an explicit --profile.")
                profile = [row[0] for row in targets]
            else:
                profile = [_action(action.strip()) for action in args.profile.split(",")]
                _profile(profile)
            for i, probability in (_assignments(args.mix) or {}).items():
                if profile[i] is None:
                    if probability:
                        raise ValueError("A positive --mix probability needs an aimed target.")
                else:
                    profile[i] = {None: 1 - probability, profile[i]: probability}
            print(f"Stationary equilibrium: {is_equilibrium(game, profile)}.")
            print("Initial utilities: (" + ", ".join(map(str, evaluate(game, profile)[order[0]])) + ").")
            return
        if shooting is not None or interpolation is not None:
            found = pure_full_equilibria(build_game(p, order, shooting, interpolation))
        else:
            found = pure_equilibria(p, order)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(f"Complete pure stationary equilibria: {len(found)}.")
    for eq in found:
        lower = ", ".join(f"without {LABELS[c.family.missing]}: {c.weak_shoot}" for c in eq.game.continuations)
        actions = "; ".join(f"{LABELS[i]}: " + ("pass" if target is None else f"shoot {LABELS[target]}")
                            for i, target in enumerate(eq.profile))
        values = ", ".join(map(str, eq.values[order[0]]))
        print(f"  Weak truel firing ({lower}); {actions}; initial utilities ({values}).")


if __name__ == "__main__":
    main()
