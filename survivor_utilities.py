"""Exact stationary elimination games with arbitrary survivor-set utilities.

Player ``i`` receives ``utilities[S][i]`` when ``S`` is the eventual nonempty
survivor set, whether or not ``i`` belongs to ``S``. Accuracies may be tied and
lie in (0, 1]. The fixed cyclic order skips eliminated players. Infinite play
with a constant survivor set receives the prescribed utility of that set.

This module evaluates complete stationary behavioral profiles, verifies them
against arbitrary unilateral deviations, and enumerates all pure equilibria
of a current survivor set after smaller-state continuations have been fixed.
It does not assume stationary equilibria exist for arbitrary utility tables.

Subset keys may be strings such as "ABC" or iterables of player indices.
Within a subset, give either a mapping from players to actions/distributions,
or a sequence in increasing player-index order. An action is None / "pass"
or a target player; a distribution is an exact probability mapping over actions.
Every nonterminal survivor subset must have an explicit profile. Utility
vectors always include every original player, including eliminated players.

Example::

    game = build_game(("1/3", "2/3"), {
        "A": (1, 0), "B": (0, 1), "AB": (0, 0),
    })
    profile = {"AB": {"A": "B", "B": "A"}}
    values = evaluate(game, profile)
    assert values[(frozenset((0, 1)), 0)] == (F(3, 7), F(4, 7))
    assert is_equilibrium(game, profile)

The implementation uses only the Python standard library and exact fractions.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from string import ascii_uppercase


def _fraction(value):
    return F(str(value)) if isinstance(value, float) else F(value)


def _player(value, count):
    if isinstance(value, str) and len(value) == 1 and value.upper() in ascii_uppercase:
        value = ascii_uppercase.index(value.upper())
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value < count:
        return value
    raise ValueError(f"Invalid player: {value!r}")


def _subset(value, count):
    if isinstance(value, int):
        value = (value,)
    items = tuple(_player(i, count) for i in value)
    if not items or len(set(items)) != len(items):
        raise ValueError("A survivor set must be nonempty and have no repeated player.")
    return frozenset(items)


def _subsets(players, minimum_size=1, proper=False):
    players = tuple(sorted(players))
    upper = len(players) if proper else len(players) + 1
    return tuple(frozenset(subset) for size in range(minimum_size, upper)
                 for subset in combinations(players, size))


def _actions(survivors, player):
    return (None,) + tuple(sorted(survivors - {player}))


def _row(survivors, player, strategy, count):
    distribution = strategy if isinstance(strategy, Mapping) else {strategy: 1}
    actions = _actions(survivors, player)
    masses = {action: F(0) for action in actions}
    for action, probability in distribution.items():
        action = None if action is None or action == "pass" else _player(action, count)
        probability = _fraction(probability)
        if action not in masses or probability < 0:
            raise ValueError("A target must be another survivor and probabilities must be nonnegative.")
        masses[action] += probability
    if sum(masses.values()) != 1:
        raise ValueError("Each action distribution must sum exactly to one.")
    return tuple(masses[action] for action in actions)


def _stage_profile(survivors, profile, count):
    if isinstance(profile, Mapping):
        rows = {}
        for player, strategy in profile.items():
            player = _player(player, count)
            if player in rows:
                raise ValueError("A stage profile repeats a player.")
            rows[player] = strategy
        if set(rows) != set(survivors):
            raise ValueError("A stage profile must specify exactly its surviving players.")
    else:
        profile = tuple(profile)
        if len(profile) != len(survivors):
            raise ValueError("A stage profile requires one row per surviving player.")
        rows = dict(zip(sorted(survivors), profile))
    return {i: _row(survivors, i, rows[i], count) for i in sorted(survivors)}


def _profile(profile, count, required):
    if not isinstance(profile, Mapping):
        raise ValueError("A complete profile must map survivor sets to stage profiles.")
    result = {}
    for survivors, rows in profile.items():
        survivors = _subset(survivors, count)
        if survivors in result:
            raise ValueError("A profile repeats a survivor set.")
        if len(survivors) < 2:
            raise ValueError("Singleton survivor states are terminal and take no strategy.")
        result[survivors] = _stage_profile(survivors, rows, count)
    missing = set(required) - result.keys()
    if missing:
        raise ValueError(f"Missing stage profiles: {sorted(tuple(sorted(s)) for s in missing)}")
    return result


@dataclass(frozen=True)
class Game:
    """A utility table and physical rules, constructed by :func:`build_game`."""

    p: tuple[F, ...]
    order: tuple[int, ...]
    utilities: dict[frozenset[int], tuple[F, ...]]

    @property
    def players(self):
        return tuple(range(len(self.p)))


def utility_table(count, payoff):
    """Construct every utility vector from ``payoff(player, survivor_set)``.

    The callback receives a frozenset of integer player indices. Its result is
    converted to an exact fraction. This is a convenience for structured utility
    families; :func:`build_game` also accepts explicit tables.
    """
    if not isinstance(count, int) or isinstance(count, bool) or count < 1:
        raise ValueError("The player count must be a positive integer.")
    return {survivors: tuple(_fraction(payoff(i, survivors)) for i in range(count))
            for survivors in _subsets(range(count))}


def build_game(p, utilities, order=None):
    """Validate positive accuracies, cyclic order, and a complete utility table.

    Every nonempty subset must appear exactly once. Values can be full payoff
    sequences or mappings indexed by every original player. No normalization,
    zero-death-payoff restriction, or monotonicity assumption is imposed.
    """
    p = tuple(_fraction(x) for x in p)
    count = len(p)
    if not p or any(x <= 0 or x > 1 for x in p):
        raise ValueError("Supply one or more accuracies in (0, 1].")
    order = tuple(range(count)) if order is None else tuple(_player(i, count) for i in order)
    if len(order) != count or set(order) != set(range(count)):
        raise ValueError("The cyclic order must contain every player exactly once.")
    table = {}
    for survivors, values in utilities.items():
        survivors = _subset(survivors, count)
        if survivors in table:
            raise ValueError("The utility table repeats a survivor set.")
        if isinstance(values, Mapping):
            indexed = {}
            for player, value in values.items():
                player = _player(player, count)
                if player in indexed:
                    raise ValueError("A utility vector repeats a player.")
                indexed[player] = _fraction(value)
            if set(indexed) != set(range(count)):
                raise ValueError("A utility vector must include every original player.")
            values = tuple(indexed[i] for i in range(count))
        else:
            values = tuple(_fraction(x) for x in values)
            if len(values) != count:
                raise ValueError("A utility vector must include every original player.")
        table[survivors] = values
    if set(table) != set(_subsets(range(count))):
        raise ValueError("The utility table must contain every nonempty survivor subset.")
    return Game(p, order, table)


@dataclass(frozen=True)
class Stage:
    """A current survivor set with one consistent collection of lower values.

    ``lower_verified`` records whether build_stage checked all smaller-state
    strategies. A stage certificate alone is conditional on those strategies
    being equilibria. ``exits[i,j]`` is the full payoff vector after i kills j.
    """

    game: Game
    survivors: frozenset[int]
    order: tuple[int, ...]
    exits: dict[tuple[int, int], tuple[F, ...]]
    lower_verified: bool


def _next(game, survivors, shooter):
    offset = game.order.index(shooter)
    for distance in range(1, len(game.order) + 1):
        candidate = game.order[(offset + distance) % len(game.order)]
        if candidate in survivors:
            return candidate
    raise ValueError("A survivor set must be nonempty.")


def _stage(game, survivors, values, lower_verified=False):
    exits = {}
    for shooter in survivors:
        for target in survivors - {shooter}:
            remaining = survivors - {target}
            next_player = _next(game, remaining, shooter)
            exits[shooter, target] = values[remaining, next_player]
    return Stage(game, survivors, tuple(i for i in game.order if i in survivors),
                 exits, lower_verified)


def _evaluate_stage(stage, profile):
    count = len(stage.game.p)
    q, rewards = {}, {}
    for shooter in stage.survivors:
        reward, hit_total = [F(0)] * count, F(0)
        for action, mass in zip(_actions(stage.survivors, shooter), profile[shooter]):
            if action is None:
                continue
            hit = stage.game.p[shooter] * mass
            hit_total += hit
            reward = [old + hit * value for old, value in zip(reward, stage.exits[shooter, action])]
        q[shooter], rewards[shooter] = 1 - hit_total, tuple(reward)
    denominator = 1 - prod(q.values())
    if denominator == 0:
        # All players pass forever. This is a prescribed payoff, never a
        # freely selectable solution of singular Bellman equations.
        return {i: stage.game.utilities[stage.survivors] for i in stage.survivors}
    result = {}
    for offset, start in enumerate(stage.order):
        prefix, payoff = F(1), [F(0)] * count
        for step in range(len(stage.order)):
            shooter = stage.order[(offset + step) % len(stage.order)]
            payoff = [old + prefix * value for old, value in zip(payoff, rewards[shooter])]
            prefix *= q[shooter]
        result[start] = tuple(value / denominator for value in payoff)
    return result


def _evaluate(game, profile, subsets):
    values = {}
    for survivors in subsets:
        if len(survivors) == 1:
            player = next(iter(survivors))
            values[survivors, player] = game.utilities[survivors]
        else:
            stage_values = _evaluate_stage(_stage(game, survivors, values), profile[survivors])
            values.update(((survivors, i), value) for i, value in stage_values.items())
    return values


def evaluate(game, profile):
    """Return exact values at every physical state, including singleton states.

    Keys are ``(frozenset(survivor_indices), next_shooter_index)``; each value is
    a tuple with one payoff per original player. The supplied profile need not
    be an equilibrium. Eliminated players' utilities are propagated unchanged
    by the same expectation calculations as living players' utilities.
    """
    subsets = _subsets(game.players)
    profile = _profile(profile, len(game.p), (s for s in subsets if len(s) >= 2))
    return _evaluate(game, profile, subsets)


def outcome_probabilities(game, profile):
    """Return the distribution of the eventual survivor set at every state.

    The result maps each physical state to a sparse dictionary from eventual
    survivor sets to exact probabilities. It is independent of the utility
    table. Every all-pass survivor set is treated as an absorbing outcome.
    """
    subsets = _subsets(game.players)
    profile = _profile(profile, len(game.p), (s for s in subsets if len(s) >= 2))
    # Evaluate indicator utility vectors for all nonempty survivor outcomes.
    # This uses the same finite triangular recursion as the payoff evaluator.
    count = len(subsets)
    indicators = {s: tuple(F(s == t) for t in subsets) for s in subsets}
    values = {}
    for survivors in subsets:
        if len(survivors) == 1:
            values[survivors, next(iter(survivors))] = indicators[survivors]
            continue
        q, rewards = {}, {}
        for shooter in survivors:
            reward, hit_total = [F(0)] * count, F(0)
            for action, mass in zip(_actions(survivors, shooter), profile[survivors][shooter]):
                if action is None:
                    continue
                hit = game.p[shooter] * mass
                hit_total += hit
                remaining = survivors - {action}
                exit_value = values[remaining, _next(game, remaining, shooter)]
                reward = [old + hit * value for old, value in zip(reward, exit_value)]
            q[shooter], rewards[shooter] = 1 - hit_total, tuple(reward)
        denominator = 1 - prod(q.values())
        order = tuple(i for i in game.order if i in survivors)
        for offset, start in enumerate(order):
            if denominator == 0:
                values[survivors, start] = indicators[survivors]
                continue
            prefix, payoff = F(1), [F(0)] * count
            for step in range(len(order)):
                shooter = order[(offset + step) % len(order)]
                payoff = [old + prefix * value for old, value in zip(payoff, rewards[shooter])]
                prefix *= q[shooter]
            values[survivors, start] = tuple(value / denominator for value in payoff)
    return {state: {s: probability for s, probability in zip(subsets, distribution) if probability}
            for state, distribution in values.items()}


@dataclass(frozen=True)
class Deviation:
    """A profitable permanent pure deviation at one current survivor set."""

    survivors: frozenset[int]
    player: int
    action: int | None
    starting_turn: int
    original: F
    alternative: F

    @property
    def gain(self):
        return self.alternative - self.original


@dataclass(frozen=True)
class EquilibriumCertificate:
    """Exact stagewise checks, sufficient against arbitrary unilateral deviations."""

    values: dict[tuple[frozenset[int], int], tuple[F, ...]]
    deviations: tuple[Deviation, ...]
    verified_subsets: tuple[frozenset[int], ...]

    @property
    def is_equilibrium(self):
        return not self.deviations


def _stage_deviations(stage, profile, values):
    deviations = []
    for player in sorted(stage.survivors):
        for action in _actions(stage.survivors, player):
            alternative = dict(profile)
            alternative[player] = _row(stage.survivors, player, action, len(stage.game.p))
            deviating = _evaluate_stage(stage, alternative)
            for start in stage.order:
                original, changed = values[start][player], deviating[start][player]
                if changed > original:
                    deviations.append(Deviation(stage.survivors, player, action, start,
                                                original, changed))
    return tuple(deviations)


def _certificate(game, profile, subsets):
    values = _evaluate(game, profile, subsets)
    deviations = []
    nonterminal = tuple(s for s in subsets if len(s) >= 2)
    for survivors in nonterminal:
        stage = _stage(game, survivors, values)
        stage_values = {i: values[survivors, i] for i in survivors}
        deviations.extend(_stage_deviations(stage, profile[survivors], stage_values))
    return EquilibriumCertificate(values, tuple(deviations), nonterminal)


def equilibrium_certificate(game, profile):
    """Check every state against every complete pure current-stage deviation.

    A deviation changes the player's action at every future visit to this
    survivor set, then follows the specified smaller-state policies. Passing
    forever is included, so the check detects improvements missed by one-shot
    inequalities when a sole active shooter prefers coexistence.

    These finite checks characterize stationary Markov-perfect equilibria,
    even against history-dependent unilateral deviations. Induct on survivor
    set size. If an opponent shoots with positive probability, the first exit
    occurs almost surely with a uniform geometric tail; the player's one
    controlled state has an optimal deterministic stationary action. If all
    opponents pass, every deviation gives a convex combination of the
    coexistence payoff and successful-hit continuation payoffs; permanent
    passing or repeatedly choosing a best target attains the largest one.
    The argument permits negative utilities and dead-player externalities.
    """
    subsets = _subsets(game.players)
    profile = _profile(profile, len(game.p), (s for s in subsets if len(s) >= 2))
    return _certificate(game, profile, subsets)


def is_equilibrium(game, profile):
    """Return whether a complete stationary profile is a Markov-perfect equilibrium."""
    return equilibrium_certificate(game, profile).is_equilibrium


def build_stage(game, survivors, lower_profile, verify_lower=True):
    """Fix the smaller-state continuation policies for a current survivor set.

    ``lower_profile`` must specify every nonterminal proper subset of
    ``survivors``. Other well-formed stage rows may be present and are ignored.
    By default all relevant lower policies are checked and a non-equilibrium
    selection raises ValueError. With verify_lower=False, stage results are
    conditional and are not certificates of a complete-game equilibrium.
    """
    survivors = _subset(survivors, len(game.p))
    if len(survivors) < 2:
        raise ValueError("A stage requires at least two surviving players.")
    subsets = _subsets(survivors, proper=True)
    profile = _profile(lower_profile, len(game.p), (s for s in subsets if len(s) >= 2))
    if verify_lower:
        certificate = _certificate(game, profile, subsets)
        if not certificate.is_equilibrium:
            raise ValueError("The selected lower-state policies are not equilibria.")
        values = certificate.values
    else:
        values = _evaluate(game, profile, subsets)
    return _stage(game, survivors, values, lower_verified=bool(verify_lower))


def evaluate_stage(stage, profile):
    """Return current-stage payoff vectors indexed by the next surviving shooter."""
    profile = _stage_profile(stage.survivors, profile, len(stage.game.p))
    return _evaluate_stage(stage, profile)


def stage_equilibrium_certificate(stage, profile):
    """Check the current stage, conditional on its smaller-state continuations."""
    profile = _stage_profile(stage.survivors, profile, len(stage.game.p))
    values = _evaluate_stage(stage, profile)
    deviations = _stage_deviations(stage, profile, values)
    return EquilibriumCertificate({(stage.survivors, i): v for i, v in values.items()},
                                  deviations, (stage.survivors,))


def stage_is_equilibrium(stage, profile):
    """Return whether this stage's stationary policy is an equilibrium extension."""
    return stage_equilibrium_certificate(stage, profile).is_equilibrium


@dataclass(frozen=True)
class PureStageEquilibrium:
    """A pure equilibrium of one stage, conditional on fixed lower continuations."""

    profile: dict[int, int | None]
    values: dict[int, tuple[F, ...]]


def pure_stage_equilibria(stage):
    """Enumerate exactly all pure current-stage equilibrium policies.

    There are m**m candidates for m current survivors. An empty result does
    not by itself rule out mixed equilibria. No representative is chosen from
    any lower-state equilibrium family; those choices are already in stage.
    """
    players = tuple(sorted(stage.survivors))
    profiles = tuple(product(*(_actions(stage.survivors, i) for i in players)))
    values = {}
    for profile in profiles:
        canonical = _stage_profile(stage.survivors, profile, len(stage.game.p))
        values[profile] = _evaluate_stage(stage, canonical)
    result = []
    for profile in profiles:
        if all(values[profile[:offset] + (action,) + profile[offset + 1:]][start][player]
               <= values[profile][start][player]
               for offset, player in enumerate(players)
               for action in _actions(stage.survivors, player)
               for start in players):
            result.append(PureStageEquilibrium(dict(zip(players, profile)), values[profile]))
    return tuple(result)
