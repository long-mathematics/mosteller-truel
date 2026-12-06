"""Polynomial equilibrium certificates for arbitrary finite elimination games.

This optional SymPy module compiles complete stationary equilibrium conditions
without dividing by cyclic-prefix probabilities. It supports tied accuracies,
several perfect shooters, signed utilities, and exact algebraic strategies.

compile_stage fixes exact algebraic smaller-state continuations and returns a
division-free polynomial system in current target probabilities. compile_game
keeps every smaller-state value as a shared variable, yielding a complete
piecewise-quadratic system for the entire game. It can also retain utilities
as symbolic parameters. Neither function performs quantifier elimination.

evaluate is an algebraic counterpart of the standard-library evaluator:
the physical game and utilities are rational, but the strategy may use exact
real algebraic probabilities. No floating-point sign tolerance is used.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

try:
    import sympy as sp
except ImportError as exc:  # pragma: no cover
    raise ImportError("n_player_mixed requires the optional SymPy package.") from exc

import survivor_utilities as games
from four_player_mixed import _sign


def _scalar(value):
    """Convert an exact real algebraic scalar, interpreting decimals rationally."""
    if isinstance(value, (str, float, sp.Float)):
        value = sp.Rational(str(value))
    elif hasattr(value, "numerator") and hasattr(value, "denominator"):
        value = sp.Rational(value.numerator, value.denominator)
    else:
        value = sp.sympify(value)
    if not value.is_number or value.is_real is not True or value.is_algebraic is not True:
        raise ValueError("Supply a finite exact real algebraic number.")
    return value


def _row(survivors, player, strategy, count):
    distribution = strategy if isinstance(strategy, Mapping) else {strategy: 1}
    result = {action: sp.S.Zero for action in games._actions(survivors, player)}
    for action, probability in distribution.items():
        action = None if action is None or action == "pass" else games._player(action, count)
        probability = _scalar(probability)
        if action not in result or _sign(probability) < 0:
            raise ValueError("A target must be another survivor and probabilities nonnegative.")
        result[action] += probability
    if _sign(sum(result.values()) - 1):
        raise ValueError("Every strategy row must sum exactly to one.")
    return result


def _stage_rows(survivors, profile, count):
    players = tuple(sorted(survivors))
    if isinstance(profile, Mapping):
        raw = {}
        for player, row in profile.items():
            player = games._player(player, count)
            if player in raw:
                raise ValueError("A stage profile repeats a player.")
            raw[player] = row
        if set(raw) != set(survivors):
            raise ValueError("Specify exactly the current surviving players.")
    else:
        profile = tuple(profile)
        if len(profile) != len(players):
            raise ValueError("Supply one row per current surviving player.")
        raw = dict(zip(players, profile))
    return {i: _row(survivors, i, raw[i], count) for i in players}


def _full_rows(game, profile):
    if not isinstance(profile, Mapping):
        raise ValueError("A complete profile must map survivor sets to stage profiles.")
    count, result = len(game.p), {}
    for survivors, rows in profile.items():
        survivors = games._subset(survivors, count)
        if len(survivors) < 2 or survivors in result:
            raise ValueError("Nonterminal survivor sets must appear exactly once.")
        result[survivors] = _stage_rows(survivors, rows, count)
    required = set(games._subsets(game.players, minimum_size=2))
    if set(result) != required:
        raise ValueError("Specify every nonterminal survivor set.")
    return result


def _cycle_values(order, accuracies, exits, coexistence, rows):
    count = len(coexistence)
    q, rewards = {}, {}
    for i in order:
        s = sum(probability for target, probability in rows[i].items() if target is not None)
        q[i] = sp.cancel(1 - _scalar(accuracies[i]) * s)
        rewards[i] = tuple(sp.cancel(_scalar(accuracies[i]) * sum(
            probability * exits[i, target][k]
            for target, probability in rows[i].items() if target is not None))
            for k in range(count))
    denominator = sp.cancel(1 - sp.prod(q.values()))
    if _sign(denominator) == 0:
        return {i: tuple(map(_scalar, coexistence)) for i in order}
    result = {}
    for offset, start in enumerate(order):
        numerator, prefix = [sp.S.Zero] * count, sp.S.One
        for distance in range(len(order)):
            actor = order[(offset + distance) % len(order)]
            numerator = [old + prefix * reward
                         for old, reward in zip(numerator, rewards[actor])]
            prefix *= q[actor]
        result[start] = tuple(sp.cancel(value / denominator) for value in numerator)
    return result


def _evaluate_rows(game, rows):
    values = {}
    for survivors in games._subsets(game.players):
        if len(survivors) == 1:
            values[survivors, next(iter(survivors))] = tuple(
                map(_scalar, game.utilities[survivors]))
            continue
        order = tuple(i for i in game.order if i in survivors)
        exits = {}
        for i in survivors:
            for j in survivors - {i}:
                remaining = survivors - {j}
                exits[i, j] = values[remaining, games._next(game, remaining, i)]
        current = _cycle_values(order, game.p, exits, game.utilities[survivors],
                                rows[survivors])
        values.update(((survivors, i), value) for i, value in current.items())
    return values


def evaluate(game, profile):
    """Evaluate a complete rational/algebraic profile at every physical state.

    Keys and payoff-vector ordering agree with survivor_utilities.evaluate.
    Every utility coordinate is retained, including eliminated players.
    """
    return _evaluate_rows(game, _full_rows(game, profile))


def _holds(formula, substitutions):
    """Decide a fully substituted real-algebraic formula by exact signs."""
    if formula is sp.true or formula is True:
        return True
    if formula is sp.false or formula is False:
        return False
    if isinstance(formula, sp.And):
        return all(_holds(arg, substitutions) for arg in formula.args)
    if isinstance(formula, sp.Or):
        return any(_holds(arg, substitutions) for arg in formula.args)
    if isinstance(formula, sp.Not):
        return not _holds(formula.args[0], substitutions)
    expression = sp.cancel((formula.lhs - formula.rhs).xreplace(substitutions))
    if expression.free_symbols:
        raise ValueError("A polynomial certificate still has unassigned variables.")
    sign = _sign(expression)
    operations = {
        "==": lambda: sign == 0, "!=": lambda: sign != 0,
        ">=": lambda: sign >= 0, "<=": lambda: sign <= 0,
        ">": lambda: sign > 0, "<": lambda: sign < 0,
    }
    return operations[formula.rel_op]()


def _and(*arguments):
    return sp.And(*arguments, evaluate=False)


def _or(*arguments):
    return sp.Or(*arguments, evaluate=False)


def _eq(left, right=0):
    return sp.Eq(left, right, evaluate=False)


def _ge(left, right=0):
    return sp.Ge(left, right, evaluate=False)


def _gt(left, right=0):
    return sp.Gt(left, right, evaluate=False)


@dataclass(frozen=True)
class StageSystem:
    """Complete fixed-continuation polynomial equilibrium correspondence.

    probabilities[(i,j)] is a target-probability symbol in original indices.
    responses[i] is R_i. formula includes the independently valued all-pass
    branch and sole-active safeguards. Lower validity is recorded separately.
    """

    stage: games.Stage
    probabilities: dict
    firing: dict
    miss: dict
    cycle_failure: object
    best_values: dict
    best_targets: dict
    responses: dict
    all_pass_allowed: bool
    formula: object

    @property
    def variables(self):
        return tuple(self.probabilities.values())

    @property
    def lower_verified(self):
        return self.stage.lower_verified

    def substitutions(self, profile):
        rows = _stage_rows(self.stage.survivors, profile, len(self.stage.game.p))
        return {symbol: rows[i][j] for (i, j), symbol in self.probabilities.items()}

    def contains(self, profile):
        """Check a rational/algebraic strategy, including several perfect shooters."""
        return _holds(self.formula, self.substitutions(profile))

    def evaluate(self, profile):
        rows = _stage_rows(self.stage.survivors, profile, len(self.stage.game.p))
        exits = {key: tuple(map(_scalar, value)) for key, value in self.stage.exits.items()}
        return _cycle_values(self.stage.order, self.stage.game.p, exits,
                             self.stage.game.utilities[self.stage.survivors], rows)


def compile_stage(stage):
    """Compile every stationary mixed equilibrium for fixed algebraic continuations.

    With q_i=1-p_i s_i, let Q_i be the other players' cycle miss product,
    E_i their ordered successful-hit contribution, and R_i=r_i(1-Q_i)-E_i.
    On a proper profile the best-response conditions are
    s_i*R_i >= 0 and (1-s_i)*R_i <= 0, with all shots on best targets.

    For each i with r_i<u_i(S), require a positive firing rate from someone
    else. This removes precisely the invalid sole-active faces. All-pass is
    included separately iff u_i(S)>=r_i for every living player.
    No prefix division is used, even at Q=0.
    """
    if not isinstance(stage, games.Stage):
        raise TypeError("Supply a survivor_utilities.Stage.")
    players = tuple(sorted(stage.survivors))
    count = len(players)
    if count < 2 or set(stage.order) != set(players) or len(stage.order) != count:
        raise ValueError("A stage needs at least two survivors in one cyclic order.")
    tag = "_".join(str(i) for i in players)
    probabilities = {(i, j): sp.Symbol(f"x_{tag}__{i}_{j}", real=True)
                     for i in players for j in players if i != j}
    firing = {i: sum(probabilities[i, j] for j in players if j != i) for i in players}
    miss = {i: 1 - _scalar(stage.game.p[i]) * firing[i] for i in players}
    exits = {key: tuple(map(_scalar, value)) for key, value in stage.exits.items()}
    expected = {(i, j) for i in players for j in players if i != j}
    if set(exits) != expected:
        raise ValueError("The stage must supply every successful-hit continuation.")
    best = {}
    for i in players:
        candidates = tuple(exits[i, j][i] for j in players if j != i)
        best[i] = candidates[0]
        for candidate in candidates[1:]:
            if _sign(candidate - best[i]) > 0:
                best[i] = candidate
    targets = {i: tuple(j for j in players if j != i and _sign(exits[i, j][i] - best[i]) == 0)
               for i in players}
    coexistence = stage.game.utilities[stage.survivors]
    simplex = [_ge(x) for x in probabilities.values()] + [_ge(1 - firing[i]) for i in players]
    proper = [_gt(sum(firing.values()))]
    proper.extend(_eq(probabilities[i, j]) for (i, j) in probabilities if j not in targets[i])
    responses = {}
    for i in players:
        offset = stage.order.index(i)
        prefix, expected_exit = sp.S.One, sp.S.Zero
        for step in range(1, count):
            actor = stage.order[(offset + step) % count]
            expected_exit += prefix * _scalar(stage.game.p[actor]) * sum(
                probabilities[actor, j] * exits[actor, j][i] for j in players if j != actor)
            prefix *= miss[actor]
        response = sp.expand(best[i] * (1 - prefix) - expected_exit)
        responses[i] = response
        proper.extend((_ge(firing[i] * response), _ge(-(1 - firing[i]) * response)))
        if _sign(best[i] - _scalar(coexistence[i])) < 0:
            proper.append(_gt(sum(firing[j] for j in players if j != i)))
    all_pass_allowed = all(_sign(_scalar(coexistence[i]) - best[i]) >= 0 for i in players)
    all_pass = _eq(sum(firing.values())) if all_pass_allowed else sp.false
    formula = _and(*simplex, _or(all_pass, _and(*proper)))
    return StageSystem(stage, probabilities, firing, miss, sp.prod(miss.values()),
                       best, targets, responses, all_pass_allowed, formula)


def _tag(survivors):
    return "_".join(str(i) for i in sorted(survivors))


@dataclass(frozen=True)
class GameSystem:
    """The whole stationary equilibrium set as a shared quadratic system.

    For fixed accuracies, all polynomial relations in formula have degree at
    most two in target probabilities, values, and optional utility parameters.
    Disjunctions select all-pass classes and impose the permanent-pass tests.

    Projecting values gives exactly all stationary equilibria. This exports
    that formula and checks candidates; it does not run quantifier elimination.
    """

    game: games.Game
    probabilities: dict
    values: dict
    utility_symbols: dict
    stage_formulas: dict
    formula: object

    @property
    def variables(self):
        value_symbols = tuple(value for (survivors, _, _), value in self.values.items()
                              if len(survivors) >= 2)
        return tuple(self.probabilities.values()) + value_symbols + tuple(self.utility_symbols.values())

    def evaluate(self, profile, utilities=None):
        game = self.game if utilities is None else games.build_game(
            self.game.p, utilities, self.game.order)
        return evaluate(game, profile)

    def substitutions(self, profile, values=None, utilities=None):
        if utilities is not None and not self.utility_symbols:
            raise ValueError("Compile symbolic_utilities=True to vary the utility table.")
        game = self.game if utilities is None else games.build_game(
            self.game.p, utilities, self.game.order)
        rows = _full_rows(game, profile)
        actual = _evaluate_rows(game, rows) if values is None else values
        result = {symbol: rows[survivors][i][j]
                  for (survivors, i, j), symbol in self.probabilities.items()}
        for (survivors, start, player), symbol in self.values.items():
            if len(survivors) >= 2:
                result[symbol] = _scalar(actual[survivors, start][player])
        result.update({symbol: _scalar(game.utilities[survivors][player])
                       for (survivors, player), symbol in self.utility_symbols.items()})
        return result

    def contains(self, profile, values=None, utilities=None):
        """Check a complete profile using actual values or a supplied value witness."""
        return _holds(self.formula, self.substitutions(profile, values, utilities))


def compile_game(game, symbolic_utilities=False):
    """Compile the full stationary equilibrium correspondence for any finite n.

    Shared value variables enforce the same smaller continuation for all entry
    routes. Cyclic value equations and all Bellman inequalities always hold.
    If no one fires, also impose V=u(S). If all opponents pass, additionally
    impose V_i>=u_i(S). These linear guards avoid active-set enumeration.

    With symbolic_utilities=True every u_i(S) remains a real parameter. The
    supplied game gives physical rules and the default candidate-checking table.
    """
    if not isinstance(game, games.Game):
        raise TypeError("Supply a survivor_utilities.Game.")
    subsets = games._subsets(game.players)
    utility_symbols = {}
    utilities = {}
    for survivors in subsets:
        utilities[survivors] = []
        for player in game.players:
            if symbolic_utilities:
                value = sp.Symbol(f"u_{_tag(survivors)}__{player}", real=True)
                utility_symbols[survivors, player] = value
            else:
                value = _scalar(game.utilities[survivors][player])
            utilities[survivors].append(value)
        utilities[survivors] = tuple(utilities[survivors])
    probabilities, values = {}, {}
    for survivors in subsets:
        for start in sorted(survivors):
            for player in game.players:
                values[survivors, start, player] = (
                    utilities[survivors][player] if len(survivors) == 1 else
                    sp.Symbol(f"v_{_tag(survivors)}__{start}_{player}", real=True))
            if len(survivors) >= 2:
                for target in sorted(survivors - {start}):
                    probabilities[survivors, start, target] = sp.Symbol(
                        f"x_{_tag(survivors)}__{start}_{target}", real=True)
    stage_formulas = {}
    for survivors in subsets:
        if len(survivors) == 1:
            continue
        order = tuple(i for i in game.order if i in survivors)
        firing = {i: sum(probabilities[survivors, i, j] for j in survivors if j != i)
                  for i in survivors}
        q = {i: 1 - _scalar(game.p[i]) * firing[i] for i in survivors}
        simplex = [_ge(probabilities[survivors, i, j])
                   for i in survivors for j in survivors if i != j]
        simplex.extend(_ge(1 - firing[i]) for i in survivors)
        incentives, recurrences, closed_values, guards = [], [], [], []
        for i in order:
            following = games._next(game, survivors, i)
            own = values[survivors, i, i]
            wait = values[survivors, following, i]
            incentives.append(_ge(own - wait))
            exits = {}
            for j in sorted(survivors - {i}):
                remaining = survivors - {j}
                next_player = games._next(game, remaining, i)
                exits[j] = tuple(values[remaining, next_player, k] for k in game.players)
                incentives.append(_ge(own - _scalar(game.p[i]) * exits[j][i]
                                      - (1 - _scalar(game.p[i])) * wait))
            for k in game.players:
                reward = _scalar(game.p[i]) * sum(
                    probabilities[survivors, i, j] * exits[j][k] for j in exits)
                recurrences.append(_eq(values[survivors, i, k] - reward
                                       - q[i] * values[survivors, following, k]))
                closed_values.append(_eq(values[survivors, i, k] - utilities[survivors][k]))
            guards.append(_or(_gt(sum(firing[h] for h in survivors if h != i)),
                              _ge(own - utilities[survivors][i])))
        total = sum(firing.values())
        closed_class_guard = _or(_gt(total), _and(*closed_values))
        stage_formulas[survivors] = _and(*simplex, *incentives, *recurrences,
                                        *guards, closed_class_guard)
    formula = _and(*stage_formulas.values())
    return GameSystem(game, probabilities, values, utility_symbols, stage_formulas, formula)

