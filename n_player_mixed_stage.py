"""Exact mixed-stage flow classification with any number of perfect shooters.

The input is a survivor_utilities.Stage with fixed rational continuation
values. Every positive-cycle-probability equilibrium is represented by the
usual one-parameter first-cycle flow polyhedra. At Q=0, partition the perfect
players who fire fully, and cut the cycle into blocks ending at those players.
Each block's first-hit flow sums to one. All response and capacity conditions
are linear, including off-path incentives at every perfect shooter.

The returned union is complete for every finite stage and positive accuracies,
including ties and several perfect shooters. It is conditional on the selected
lower-state policies; no stationary existence or efficient complexity is
asserted. Large target-tie polytopes can make exact vertex enumeration costly.

Strict guards retain open faces correctly: all vertices of the closed
polytope remain available, and convex combinations are tested against the
guards. Default recovery uses their admissible barycenter.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

import four_player
import four_player_mixed as projection
import survivor_utilities as games
import survivor_utility_mixed as ordinary

sp = projection.sp


def _fraction(value):
    try:
        return games._fraction(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Flow projection requires rational parameters and continuation values; "
                         "use n_player_mixed.compile_stage for algebraic coefficients.") from exc


@dataclass(frozen=True)
class _Data:
    players: tuple
    p: tuple
    order: tuple
    exits: dict
    coexistence: tuple
    best: tuple
    targets: tuple

    @property
    def perfect(self):
        return tuple(i for i, p in enumerate(self.p) if p == 1)


def _data(stage):
    if not isinstance(stage, games.Stage):
        raise TypeError("Supply a survivor_utilities.Stage.")
    players = tuple(sorted(stage.survivors))
    count = len(players)
    if count < 2:
        raise ValueError("A stage needs at least two survivors.")
    local = {i: k for k, i in enumerate(players)}
    p = tuple(_fraction(stage.game.p[i]) for i in players)
    if any(value <= 0 or value > 1 for value in p):
        raise ValueError("Stage accuracies must lie in (0,1].")
    order = tuple(local[i] for i in stage.order)
    if len(order) != count or set(order) != set(range(count)):
        raise ValueError("The stage order must contain each survivor exactly once.")
    exits = {(local[i], local[j]): tuple(_fraction(values[k]) for k in players)
             for (i, j), values in stage.exits.items()}
    expected = {(i, j) for i in range(count) for j in range(count) if i != j}
    if set(exits) != expected:
        raise ValueError("Supply every successful-hit continuation.")
    coexistence = tuple(_fraction(stage.game.utilities[stage.survivors][i]) for i in players)
    best = tuple(max(exits[i, j][i] for j in range(count) if j != i) for i in range(count))
    targets = tuple(tuple(j for j in range(count) if j != i and exits[i, j][i] == best[i])
                    for i in range(count))
    return _Data(players, p, order, exits, coexistence, best, targets)


def _status(status, count):
    status = tuple(str(value).upper() for value in status)
    if len(status) != count or any(value not in ("P", "F", "I") for value in status):
        raise ValueError("Supply one P/F/I status per survivor in increasing index order.")
    return status


def _constraint(coefficients, bound, relation, label):
    """Use the existing exact projection kernel's affine-in-Q representation."""
    return four_player.ParametricConstraint(tuple(coefficients), bound, relation, label)


def _positive_template(data, status):
    count, order = len(data.players), data.order
    variables = tuple((i, j) for i in order for j in data.targets[i])
    size, zero = len(variables), (F(0), F(0))
    constraints = []

    def add(row, bound, relation, label):
        constraints.append(_constraint(row, bound, relation, label))

    for column, (i, j) in enumerate(variables):
        row = [zero] * size
        row[column] = (F(-1), F(0))
        add(row, zero, "le", f"nonnegative {i}->{j}")
    add([(F(1), F(0))] * size, (F(1), F(-1)), "eq", "one-cycle total")
    rank = {i: order.index(i) for i in range(count)}
    for i in range(count):
        capacity = [(F(1) if actor == i else data.p[i]
                     if rank[actor] < rank[i] else F(0), F(0))
                    for actor, _ in variables]
        add(capacity, (data.p[i], F(0)), "le", f"{i} capacity")
        if status[i] == "P":
            add([(F(actor == i), F(0)) for actor, _ in variables],
                zero, "eq", f"{i} passes")
        elif status[i] == "F":
            add(capacity, (data.p[i], F(0)), "eq", f"{i} fires")
        response = []
        for actor, victim in variables:
            difference = data.exits[actor, victim][i] - data.best[i]
            if actor == i:
                coefficient = zero
            elif rank[actor] > rank[i] or rank[i] == count - 1:
                coefficient = (difference, F(0))
            else:
                coefficient = (F(0), difference)
            response.append(coefficient)
        if status[i] == "P":
            response = [(-a, -b) for a, b in response]
        add(response, zero, "eq" if status[i] == "I" else "le", f"{i} response")
    guards = tuple(i for i in range(count) if data.best[i] < data.coexistence[i])
    return ordinary.StageFlowTemplate(data.players, order, variables, status,
                                      tuple(constraints), prod(1 - p for p in data.p), guards)


@dataclass(frozen=True)
class StrictFlowGuard:
    """An affine expression required to be strictly positive."""

    coefficients: tuple
    constant: object
    label: str

    def value(self, flow):
        return sp.cancel(projection._rational(self.constant) + sum(
            projection._rational(a) * x for a, x in zip(self.coefficients, flow)))


@dataclass(frozen=True)
class _BlockTemplate:
    players: tuple
    p: tuple
    order: tuple
    variables: tuple
    status: tuple
    constraints: tuple
    minimum_Q: F
    blocks: tuple
    full_perfect: tuple
    guards: tuple


def _blocks(order, full_perfect):
    """Each block starts after one full perfect shooter and ends at the next."""
    endpoints = tuple(i for i in order if i in full_perfect)
    result = []
    for previous in endpoints:
        offset = order.index(previous)
        block = []
        for step in range(1, len(order) + 1):
            actor = order[(offset + step) % len(order)]
            block.append(actor)
            if actor in full_perfect:
                break
        result.append(tuple(block))
    return tuple(result)


def _block_template(data, status, full_perfect):
    blocks = _blocks(data.order, full_perfect)
    membership = {i: (b, offset) for b, block in enumerate(blocks)
                  for offset, i in enumerate(block)}
    variables = tuple((i, j) for block in blocks for i in block for j in data.targets[i])
    size, zero = len(variables), F(0)
    constraints, guards = [], []

    def add(row, bound, relation, label):
        constraints.append(_constraint(tuple((F(x), zero) for x in row),
                                       (F(bound), zero), relation, label))

    for column, (i, j) in enumerate(variables):
        row = [zero] * size
        row[column] = F(-1)
        add(row, zero, "le", f"nonnegative {i}->{j}")
    for b, block in enumerate(blocks):
        add([F(actor in block) for actor, _ in variables], 1, "eq", f"block {b} total")
    for i in range(len(data.players)):
        block_number, offset = membership[i]
        block = blocks[block_number]
        preceding = set(block[:offset])
        capacity = [F(1) if actor == i else data.p[i] if actor in preceding else zero
                    for actor, _ in variables]
        add(capacity, data.p[i], "le", f"{i} block capacity")
        if i in full_perfect or status[i] == "F":
            add(capacity, data.p[i], "eq", f"{i} fires")
        elif status[i] == "P":
            add([F(actor == i) for actor, _ in variables], zero, "eq", f"{i} passes")
        if data.p[i] == 1 and i not in full_perfect:
            # This is the slack of an already imposed non-strict capacity
            # constraint, so it is nonnegative everywhere in the closed fiber.
            guards.append(StrictFlowGuard(tuple(-x for x in capacity), F(1),
                                           f"perfect player {data.players[i]} is not full"))
        if i in full_perfect:
            # The following block starts immediately after i. With a single
            # endpoint it is the same block, including i's zero own-hit term.
            following = next(b for b, candidate in enumerate(blocks)
                             if candidate[0] == data.order[(data.order.index(i) + 1) % len(data.order)])
            relevant = set(blocks[following])
        else:
            relevant = set(block[offset + 1:])
        response = [data.exits[actor, victim][i] - data.best[i] if actor in relevant else zero
                    for actor, victim in variables]
        if status[i] == "P":
            response = [-x for x in response]
        add(response, zero, "eq" if status[i] == "I" else "le", f"{i} response")
        if data.best[i] < data.coexistence[i]:
            guards.append(StrictFlowGuard(tuple(F(actor != i) for actor, _ in variables),
                                           F(0), f"player {data.players[i]} is not alone active"))
    return _BlockTemplate(data.players, data.p, data.order, variables, status,
                          tuple(constraints), F(0), blocks, tuple(sorted(full_perfect)),
                          tuple(guards))


@dataclass(frozen=True)
class ZeroCycleCell:
    """A Q=0 block-flow polytope with every strict face condition retained.

    Vertices are the closed polytope's vertices; an individual vertex can be
    invalid. Convex combinations satisfying every strict guard recover exactly
    this cell's equilibria. All indices exposed by properties are original
    game indices. The sum of all flow masses equals the number of blocks.
    """

    template: _BlockTemplate
    vertices: tuple
    lower_verified: bool

    @property
    def players(self):
        return self.template.players

    @property
    def lower(self):
        return sp.S.Zero

    @property
    def upper(self):
        return sp.S.Zero

    @property
    def is_point(self):
        return True

    @property
    def sample_parameter(self):
        return sp.S.Zero

    @property
    def status(self):
        return self.template.status

    @property
    def variables(self):
        return tuple((self.players[i], self.players[j]) for i, j in self.template.variables)

    @property
    def order(self):
        return tuple(self.players[i] for i in self.template.order)

    @property
    def blocks(self):
        return tuple(tuple(self.players[i] for i in block) for block in self.template.blocks)

    @property
    def full_perfect(self):
        return tuple(self.players[i] for i in self.template.full_perfect)

    @property
    def strict_guards(self):
        return self.template.guards

    def flow_vertices(self, parameter=None):
        if parameter is not None and projection._sign(projection._rational(parameter)) != 0:
            raise ValueError("A zero-cycle cell requires Q=0.")
        return self.vertices

    def _weights_and_flow(self, weights=None):
        if weights is None:
            weights = (sp.Rational(1, len(self.vertices)),) * len(self.vertices)
        weights = tuple(projection._rational(value) for value in weights)
        if len(weights) != len(self.vertices) or projection._sign(sum(weights) - 1) or any(
            projection._sign(value) < 0 for value in weights
        ):
            raise ValueError("Supply nonnegative convex weights summing exactly to one.")
        flow = tuple(sp.cancel(sum(w * vertex[column] for w, vertex in zip(weights, self.vertices)))
                     for column in range(len(self.template.variables)))
        return weights, flow

    def profile(self, parameter=None, weights=None):
        """Recover an exact profile; by default use the admissible barycenter."""
        self.flow_vertices(parameter)
        _, flow = self._weights_and_flow(weights)
        for guard in self.strict_guards:
            if projection._sign(guard.value(flow)) <= 0:
                raise ValueError(f"The chosen flow violates strict guard: {guard.label}.")
        masses = dict(zip(self.template.variables, flow))
        result = {}
        for block in self.template.blocks:
            prefix = sp.S.One
            for i in block:
                if projection._sign(prefix) <= 0:
                    raise ValueError("The chosen flow has a zero recovery prefix.")
                row = {self.players[j]: sp.cancel(masses.get((i, j), 0)
                                                  / (projection._rational(self.template.p[i]) * prefix))
                       for j in range(len(self.players)) if j != i}
                row[None] = sp.cancel(1 - sum(row.values()))
                result[self.players[i]] = row
                prefix -= sum(value for (actor, _), value in masses.items() if actor == i)
        return result


@dataclass(frozen=True)
class StageEquilibriumSet:
    """All stationary equilibria for the specified lower-state continuations.

    Positive cells use one reference cycle. Zero cells use several blocks when
    several perfect shooters fire fully. Cells can overlap and must not be
    counted as distinct equilibria. all_pass is separately valued and checked.
    """

    players: tuple
    positive_cells: tuple
    zero_cells: tuple
    all_pass: dict | None
    lower_verified: bool

    @property
    def cells(self):
        return self.positive_cells + self.zero_cells


def _positive_cells(stage, data, statuses):
    result = []
    for status in statuses:
        # Q>0 forbids full firing by any perfect shooter.
        if any(status[i] == "F" for i in data.perfect):
            continue
        template = _positive_template(data, status)
        for closed in projection.project_template(template, data.p):
            if closed.is_point and projection._sign(closed.lower) == 0:
                continue
            cell = ordinary.GuardedEquilibriumCell(closed, data.players,
                                                   template.strict_guards, stage.lower_verified)
            _, flow = cell._weights_and_flow(cell.sample_parameter, None)
            if all(projection._sign(sum(value for value, (actor, _) in zip(flow, closed.variables)
                                        if actor != i)) > 0 for i in template.strict_guards):
                result.append(cell)
    return tuple(result)


def _zero_cells(stage, data, statuses, canonical):
    result = []
    for status in statuses:
        forced = frozenset(i for i in data.perfect if status[i] == "F")
        optional = tuple(i for i in data.perfect if status[i] == "I")
        # For the unrestricted union every full perfect player can be labeled
        # F, even at indifference. For an explicitly requested status retain
        # the full endpoints of I too, so its usual closed-label meaning holds.
        selections = ((),) if canonical else (
            subset for size in range(len(optional) + 1) for subset in combinations(optional, size))
        for extra in selections:
            full_perfect = forced | frozenset(extra)
            if not full_perfect:
                continue
            template = _block_template(data, status, full_perfect)
            matrices = projection._matrices(template)
            vertices = projection._vertices_at(*matrices, sp.S.Zero)
            if not vertices:
                continue
            cell = ZeroCycleCell(template, vertices, stage.lower_verified)
            _, average = cell._weights_and_flow()
            if all(projection._sign(guard.value(average)) > 0 for guard in cell.strict_guards):
                result.append(cell)
    return tuple(result)


def solve_stage(stage, statuses=None):
    """Classify every stationary mixed equilibrium of a rational stage.

    At most 3**m support systems are needed for the default union: perfect
    full shooters receive the canonical F label. An explicit status restriction
    retains I's full-firing endpoint by considering its possible perfect sets.

    This performs exact one-parameter projection and rational vertex enumeration,
    not sampling. Larger target-tie systems can be expensive. Values and target
    choices from lower states are fixed by the supplied Stage.
    """
    data = _data(stage)
    canonical = statuses is None
    if statuses is None:
        patterns = tuple(product("PFI", repeat=len(data.players)))
    else:
        if isinstance(statuses, str):
            statuses = (statuses,)
        patterns = tuple(_status(status, len(data.players)) for status in statuses)
    positive = _positive_cells(stage, data, patterns)
    zero = _zero_cells(stage, data, patterns, canonical) if data.perfect else ()
    all_pass = ({i: None for i in data.players}
                if all(c >= r for c, r in zip(data.coexistence, data.best)) else None)
    return StageEquilibriumSet(data.players, positive, zero, all_pass, stage.lower_verified)


def equilibrium_cells(stage, statuses=None):
    """Return proper cells; solve_stage additionally reports all-pass."""
    return solve_stage(stage, statuses).cells

