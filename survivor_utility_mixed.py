"""Exact mixed equilibria of a survivor-set stage with arbitrary utilities.

This optional SymPy module takes a ``survivor_utilities.Stage`` with fixed
rational lower-state continuation values. It returns every stationary stage
equilibrium as first-hit-flow polyhedra, together with an all-pass equilibrium
when one exists. The classified stage may contain any number of surviving
players, with at most one perfect shooter. Accuracies and utilities may be
tied. Larger target-tie systems can make exhaustive active-basis enumeration
expensive; no support is silently omitted.

The projection kernel is shared with ``four_player_mixed``. Unlike the
sole-survivor model, arbitrary utilities require deleting some boundary faces:
a player who prefers coexistence to every own successful-hit continuation
cannot be the only active player. Returned cells retain *all* vertices of the
closed polytope and impose explicit strict guards on their convex combinations.
Deleting invalid vertices separately would lose valid mixed equilibria.

The solver is conditional on its supplied lower-state values. It does not
jointly solve symbolic lower-continuation parameters or assert that stationary
equilibria exist for every utility table. A result's ``lower_verified`` flag
records the corresponding Stage flag.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import prod

import four_player
import four_player_mixed as projection
import survivor_utilities

sp = projection.sp
Q = projection.Q


@dataclass(frozen=True)
class StageFlowTemplate:
    """One closed P/F/I system, before its explicit strict guards.

    ``players`` maps local coordinates back to original player indices.
    ``order``, ``variables`` and ``strict_guards`` use local indices;
    ``status`` uses increasing original player-index order. Coefficients are
    exact (constant, coefficient_of_Q) pairs.
    """

    players: tuple[int, ...]
    order: tuple[int, ...]
    variables: tuple[tuple[int, int], ...]
    status: tuple[str, ...]
    constraints: tuple[four_player.ParametricConstraint, ...]
    minimum_Q: F
    strict_guards: tuple[int, ...]


def _stage_data(stage):
    if not isinstance(stage, survivor_utilities.Stage):
        raise TypeError("Supply a survivor_utilities.Stage with fixed lower-state values.")
    players = tuple(sorted(stage.survivors))
    if len(players) < 2:
        raise ValueError("A nonterminal stage requires at least two survivors.")
    local = {player: index for index, player in enumerate(players)}
    accuracies = tuple(survivor_utilities._fraction(stage.game.p[i]) for i in players)
    if any(p <= 0 or p > 1 for p in accuracies):
        raise ValueError("Stage accuracies must lie in (0, 1].")
    perfect = tuple(i for i, p in enumerate(accuracies) if p == 1)
    if len(perfect) > 1:
        raise ValueError("Flow projection supports at most one perfect shooter; "
                         "use survivor_utilities for general profile verification.")
    order = tuple(local[i] for i in stage.order)
    if len(order) != len(players) or set(order) != set(range(len(players))):
        raise ValueError("The stage order must contain each surviving player exactly once.")
    if perfect:
        # Positive recovery prefixes require that the possible perfect shooter
        # occurs last, including fibers with Q=0.
        offset = order.index(perfect[0]) + 1
        order = order[offset:] + order[:offset]
    exits = {(local[i], local[j]): tuple(survivor_utilities._fraction(value[k])
                                       for k in players)
             for (i, j), value in stage.exits.items()}
    expected = {(i, j) for i in range(len(players)) for j in range(len(players)) if i != j}
    if set(exits) != expected:
        raise ValueError("The stage must supply every shooter-target continuation.")
    coexistence = tuple(stage.game.utilities[stage.survivors][i] for i in players)
    best = tuple(max(exits[i, j][i] for j in range(len(players)) if i != j)
                 for i in range(len(players)))
    targets = tuple(tuple(j for j in range(len(players)) if j != i and exits[i, j][i] == best[i])
                    for i in range(len(players)))
    return players, accuracies, order, exits, coexistence, best, targets


def flow_template(stage, status):
    """Construct a generic stage's closed flow system and strict guards.

    Status entries P (pass), F (fire), and I (indifferent) refer to survivors
    in increasing original player-index order. I includes its endpoint firing
    probabilities, so different templates may overlap.
    """
    players, accuracies, order, exits, coexistence, best, targets = _stage_data(stage)
    count = len(players)
    status = tuple(str(value).upper() for value in status)
    if len(status) != count or any(value not in ("P", "F", "I") for value in status):
        raise ValueError("Supply one P/F/I support label for each surviving player.")
    variables = tuple((i, j) for i in order for j in targets[i])
    size = len(variables)
    zero = (F(0), F(0))
    constraints = []

    def add(coefficients, bound, relation, label):
        constraints.append(four_player.ParametricConstraint(
            tuple(coefficients), bound, relation, label))

    for column, (i, j) in enumerate(variables):
        row = [zero] * size
        row[column] = (F(-1), F(0))
        add(row, zero, "le", f"nonnegative {players[i]}->{players[j]}")
    add([(F(1), F(0))] * size, (F(1), F(-1)), "eq", "total first-cycle elimination")
    ranks = {i: order.index(i) for i in range(count)}
    for i in range(count):
        capacity = [(F(1) if actor == i else accuracies[i]
                     if ranks[actor] < ranks[i] else F(0), F(0))
                    for actor, _ in variables]
        add(capacity, (accuracies[i], F(0)), "le", f"{players[i]} accuracy capacity")
        if status[i] == "P":
            add([(F(actor == i), F(0)) for actor, _ in variables],
                zero, "eq", f"{players[i]} passes")
        elif status[i] == "F":
            add(capacity, (accuracies[i], F(0)), "eq", f"{players[i]} fires")
        response = []
        for actor, victim in variables:
            difference = exits[actor, victim][i] - best[i]
            if actor == i:
                coefficient = zero
            elif ranks[actor] > ranks[i] or ranks[i] == count - 1:
                # In the last row the common factor Q is canceled. This is
                # essential at Q=0, where an uncanceled row loses information.
                coefficient = (difference, F(0))
            else:
                coefficient = (F(0), difference)
            response.append(coefficient)
        if status[i] == "P":
            response = [(-a, -b) for a, b in response]
        add(response, zero, "eq" if status[i] == "I" else "le",
            f"{players[i]} best response")
    guards = tuple(i for i in range(count) if best[i] < coexistence[i])
    return StageFlowTemplate(players, order, variables, status, tuple(constraints),
                             prod(1 - p for p in accuracies), guards)


@dataclass(frozen=True)
class GuardedEquilibriumCell:
    """A closed flow fiber intersected with explicit strict linear guards.

    ``vertices`` includes the vertices of the *closed* polytope. A particular
    vertex may violate a strict guard even when a convex combination of such
    vertices satisfies every guard. Use ``profile`` to validate the chosen
    combination. Its default is the barycenter of all vertices, which is
    admissible in every returned cell.

    Public player/target indices are the original game's indices. Status
    positions refer to ``players``. Interval vertices are rational expressions
    in Q; point-cell vertices are exact real algebraic values.
    """

    closed_cell: projection.EquilibriumCell
    players: tuple[int, ...]
    guarded_local_players: tuple[int, ...]
    lower_verified: bool

    @property
    def status(self):
        return self.closed_cell.status

    @property
    def lower(self):
        return self.closed_cell.lower

    @property
    def upper(self):
        return self.closed_cell.upper

    @property
    def is_point(self):
        return self.closed_cell.is_point

    @property
    def vertices(self):
        return self.closed_cell.vertices

    @property
    def variables(self):
        return tuple((self.players[i], self.players[j]) for i, j in self.closed_cell.variables)

    @property
    def order(self):
        return tuple(self.players[i] for i in self.closed_cell.order)

    @property
    def strict_guards(self):
        """Players i for whom the required guard is sum_{h != i,j} u_hj > 0."""
        return tuple(self.players[i] for i in self.guarded_local_players)

    @property
    def sample_parameter(self):
        return self.lower if self.is_point else projection._between(self.lower, self.upper)

    def flow_vertices(self, parameter=None):
        return self.closed_cell.flow_vertices(parameter)

    def _weights_and_flow(self, parameter, weights):
        vertices = self.flow_vertices(parameter)
        if weights is None:
            weights = (sp.Rational(1, len(vertices)),) * len(vertices)
        weights = tuple(projection._rational(value) for value in weights)
        if len(weights) != len(vertices) or not projection._zero(sum(weights) - 1) or any(
            projection._sign(value) < 0 for value in weights
        ):
            raise ValueError("Provide one nonnegative convex weight per vertex, summing to one.")
        flow = tuple(sp.cancel(sum(weight * vertex[j]
                                   for weight, vertex in zip(weights, vertices)))
                     for j in range(len(self.closed_cell.variables)))
        return weights, flow

    def profile(self, parameter=None, weights=None):
        """Recover an equilibrium, rejecting convex combinations on removed faces.

        Omitted weights select the barycenter, not an arbitrary vertex. Supply
        Q for an interval cell. The result maps original surviving-player
        indices to dictionaries of exact algebraic action probabilities.
        """
        weights, flow = self._weights_and_flow(parameter, weights)
        for player in self.guarded_local_players:
            others = sum(value for value, (actor, _) in zip(flow, self.closed_cell.variables)
                         if actor != player)
            if projection._sign(others) <= 0:
                raise ValueError(f"Player {self.players[player]} cannot be the only active shooter: "
                                 "permanent coexistence is strictly preferable.")
        local_profile = self.closed_cell.profile(parameter, weights)
        return {self.players[i]: {None if j is None else self.players[j]: value
                                  for j, value in row.items()}
                for i, row in enumerate(local_profile)}


@dataclass(frozen=True)
class StageEquilibriumSet:
    """All stationary equilibria of one stage, conditional on lower values.

    ``cells`` may overlap and must not be counted as distinct equilibria.
    ``all_pass`` is an original-player-indexed stage profile, or None if
    permanent coexistence is not an equilibrium. Restricting ``statuses`` in
    solve_stage restricts only proper cells, not this independent all-pass test.
    """

    players: tuple[int, ...]
    cells: tuple[GuardedEquilibriumCell, ...]
    all_pass: dict[int, object] | None
    lower_verified: bool


def solve_stage(stage, statuses=None):
    """Exactly classify a rational fixed-continuation survivor-set stage.

    Without a status restriction all 3**m P/F/I systems are projected. The
    classification includes all target mixtures, isolated algebraic Q values,
    open Q intervals, and rank-drop fibers, and handles signed utilities.
    It supports at most one perfect shooter; the standard-library evaluator
    and verifier have no such restriction.
    """
    players, accuracies, _, _, coexistence, best, _ = _stage_data(stage)
    if statuses is None:
        statuses = product("PFI", repeat=len(players))
    elif isinstance(statuses, str):
        statuses = (statuses,)
    cells = []
    for status in statuses:
        template = flow_template(stage, status)
        for closed in projection.project_template(template, accuracies):
            cell = GuardedEquilibriumCell(closed, players, template.strict_guards,
                                          stage.lower_verified)
            # Each guard is a sum of nonnegative flow coordinates. It is
            # positive somewhere in the fiber iff it is positive at the
            # barycenter of all vertices. The projection already split at
            # every vertex-coordinate zero, because u>=0 is among its rows.
            # Thus the condition is constant on each open parameter cell,
            # and a single exact sample certifies whether to retain it.
            _, flow = cell._weights_and_flow(cell.sample_parameter, None)
            if all(projection._sign(sum(value for value, (actor, _) in zip(flow, closed.variables)
                                        if actor != player)) > 0
                   for player in template.strict_guards):
                cells.append(cell)
    all_pass = {player: None for player in players} if all(c >= r for c, r in zip(coexistence, best)) else None
    return StageEquilibriumSet(players, tuple(cells), all_pass, stage.lower_verified)


def equilibrium_cells(stage, statuses=None):
    """Return the proper guarded cells; use solve_stage also to obtain all-pass."""
    return solve_stage(stage, statuses).cells
