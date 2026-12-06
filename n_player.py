"""Exact recursive pure equilibria and best responses for arbitrary nuels.

The physical rules and arbitrary survivor-set utilities are supplied by
survivor_utilities.Game. All accuracies lie in (0, 1]; ties and several
perfect shooters are permitted. Computation uses only exact fractions and
the Python standard library.

iter_pure_equilibria lazily enumerates COMPLETE pure stationary
Markov-perfect equilibria. Its recursive choices are shared consistently by
every parent survivor set. An empty exhausted iterator rules out pure
stationary equilibria, not mixed equilibria. An explicit max_results
limits output and does not establish uniqueness or exhaustive enumeration.

Stage candidates use only passing and targets maximizing the acting player's
successful-hit continuation value. This reduces m**m candidates to at most
product_i(1 + len(T_i)), generically 2**m. Tied maximizing targets are all
retained because they can affect the other players' incentives.

best_response computes one deterministic stationary best response against
fixed stationary behavioral opponents, simultaneously from every physical
state. It is optimal against arbitrary unilateral behavioral deviations.
It includes permanent passing and handles signed utilities and coexistence.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product

import survivor_utilities as games


def _game(game):
    if not isinstance(game, games.Game):
        raise TypeError("Supply a survivor_utilities.Game.")
    return game


def best_targets(stage):
    """Return every own-success-maximizing target, keyed by surviving player."""
    result = {}
    for player in sorted(stage.survivors):
        best = max(stage.exits[player, target][player]
                   for target in stage.survivors if target != player)
        result[player] = tuple(target for target in sorted(stage.survivors)
                               if target != player
                               and stage.exits[player, target][player] == best)
    return result


def pure_stage_equilibria(stage):
    """Return all pure stage equilibria, conditional on fixed lower values.

    Every equilibrium shot maximizes the successful-hit continuation value.
    Consequently all nonmaximizing targets can be removed both from candidate
    profiles and from permanent-deviation checks. Testing from the deviator's
    own turn suffices; a different starting turn only multiplies its gain by
    the chance of reaching that turn before the first elimination.

    The all-pass profile and permanent-pass deviations are included. Thus this
    is not merely a one-shot Bellman test. A stage's lower_verified flag
    is inherited from its construction and is not changed here.
    """
    if not isinstance(stage, games.Stage):
        raise TypeError("Supply a survivor_utilities.Stage.")
    players = tuple(sorted(stage.survivors))
    targets = best_targets(stage)
    actions = tuple((None,) + targets[player] for player in players)
    candidates = tuple(product(*actions))
    values = {}
    for profile in candidates:
        canonical = games._stage_profile(stage.survivors, profile, len(stage.game.p))
        values[profile] = games._evaluate_stage(stage, canonical)
    result = []
    for profile in candidates:
        if all(
            values[profile[:offset] + (action,) + profile[offset + 1:]][player][player]
            <= values[profile][player][player]
            for offset, player in enumerate(players)
            for action in actions[offset]
        ):
            result.append(games.PureStageEquilibrium(
                dict(zip(players, profile)), values[profile]))
    return tuple(result)


@dataclass(frozen=True)
class PureEquilibrium:
    """A complete pure stationary equilibrium and every physical-state value."""

    profile: dict
    values: dict


def iter_pure_equilibria(game, max_results=None):
    """Lazily enumerate all consistent complete pure stationary equilibria.

    With max_results=None the enumeration is exhaustive if allowed to finish.
    A nonnegative integer explicitly limits the number of yielded profiles;
    zero requests no results. The same lower survivor-set policy is used
    regardless of its entry history. Distinct lower policies remain distinct
    complete profiles even when their payoff vectors coincide.

    States are processed in increasing survivor-set size. Repeated stages
    with identical continuation vectors reuse cached local solutions. Only
    the local pure candidates are materialized, never the Cartesian product
    of all complete profiles.
    """
    game = _game(game)
    if max_results is not None and (
        not isinstance(max_results, int) or isinstance(max_results, bool)
        or max_results < 0
    ):
        raise ValueError("max_results must be a nonnegative integer or None.")
    if max_results == 0:
        return
    subsets = games._subsets(game.players, minimum_size=2)
    values = {(frozenset((i,)), i): game.utilities[frozenset((i,))]
              for i in game.players}
    selected = {}
    cache = {}
    yielded = 0

    def stage_choices(index):
        survivors = subsets[index]
        stage = games._stage(game, survivors, values, lower_verified=True)
        key = (survivors, tuple((pair, stage.exits[pair]) for pair in sorted(stage.exits)))
        if key not in cache:
            cache[key] = pure_stage_equilibria(stage)
        return iter(cache[key])

    def remove_choice(index):
        survivors = subsets[index]
        for player in survivors:
            del values[survivors, player]
        del selected[survivors]

    # An explicit depth-first stack avoids imposing Python's recursion-depth
    # bound on the number of physical survivor subsets.
    stack, index = [], 0
    while True:
        if index == len(subsets):
            yielded += 1
            yield PureEquilibrium(
                {survivors: dict(row) for survivors, row in selected.items()},
                dict(values))
            if not subsets or (max_results is not None and yielded >= max_results):
                return
            index -= 1
            remove_choice(index)
            continue
        if len(stack) == index:
            stack.append(stage_choices(index))
        try:
            equilibrium = next(stack[index])
        except StopIteration:
            stack.pop()
            if index == 0:
                return
            index -= 1
            remove_choice(index)
            continue
        survivors = subsets[index]
        selected[survivors] = equilibrium.profile
        for player, vector in equilibrium.values.items():
            values[survivors, player] = vector
        index += 1


@dataclass(frozen=True)
class BestResponse:
    """One globally optimal unilateral stationary response.

    profile retains every opponent's original behavioral strategy and
    uses a pure action for the responding player at every state it controls.
    values are the resulting full payoff vectors. gains compares the
    responding player's value with the original profile at every state;
    eliminated-player states have gain zero.
    """

    player: int
    profile: dict
    values: dict
    gains: dict


def best_response(game, profile, player):
    """Compute a pure stationary best response at every physical state.

    Against a fixed active opponent, first exit from a survivor set has a
    uniform geometric tail, and one pure action solves the responding
    player's one-controlled-state problem. If all opponents pass, repeated
    shooting at a best target or permanent passing attains the optimum.
    Induction through smaller survivor sets therefore establishes optimality
    against arbitrary history-dependent unilateral deviations.

    Ties are resolved by the order pass, then increasing target index. The
    returned response is one maximizer, not an enumeration of all maximizers.
    Inputs and returned values are rational, with no floating tolerances.
    """
    game = _game(game)
    player = games._player(player, len(game.p))
    subsets = games._subsets(game.players)
    canonical = games._profile(profile, len(game.p),
                               (s for s in subsets if len(s) >= 2))
    original_values = games._evaluate(game, canonical, subsets)
    values, response = {}, {}
    for survivors in subsets:
        if len(survivors) == 1:
            survivor = next(iter(survivors))
            values[survivors, survivor] = game.utilities[survivors]
            continue
        stage = games._stage(game, survivors, values)
        row = canonical[survivors]
        if player in survivors:
            choice = None
            chosen_values = None
            for action in games._actions(survivors, player):
                candidate = dict(row)
                candidate[player] = games._row(survivors, player, action, len(game.p))
                candidate_values = games._evaluate_stage(stage, candidate)
                if chosen_values is None or candidate_values[player][player] > chosen_values[player][player]:
                    choice, chosen_values = action, candidate_values
            row = dict(row)
            row[player] = games._row(survivors, player, choice, len(game.p))
            stage_values = chosen_values
        else:
            stage_values = games._evaluate_stage(stage, row)
        response[survivors] = {
            survivor: dict(zip(games._actions(survivors, survivor), probabilities))
            for survivor, probabilities in row.items()
        }
        values.update(((survivors, start), vector)
                      for start, vector in stage_values.items())
    gains = {state: vector[player] - original_values[state][player]
             for state, vector in values.items()}
    return BestResponse(player, response, values, gains)

