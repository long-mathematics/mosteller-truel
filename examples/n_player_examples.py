"""Reproduce exact five- and six-player stationary nuel examples.

Run from the repository root:

    python examples/n_player_examples.py
    python examples/n_player_examples.py five --json

The output contains complete policies on every nonterminal survivor set and
the full-population payoff vector for every initial shooter. The first
example exhausts all pure profiles; the other examples explicitly request
only the first result. No assertion about absence of mixed equilibria is
made. Every returned complete profile is verified by the general permanent-
deviation certificate.

The near-perfect five-player example has every successful-hit maximum below
1/10. Thus its sum is below 1/2, and the strict sum bound used in the special
four-player existence proof cannot be extended as a universal n-player lemma.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
from string import ascii_uppercase
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import n_player
import survivor_utilities as games


PARAMETERS = {
    "five": ("1/5", "2/5", "3/5", "4/5", "1"),
    "six": ("1/6", "1/3", "1/2", "2/3", "5/6", "1"),
    "near-perfect": ("91/100", "93/100", "95/100", "97/100", "99/100"),
}


def compute_example(name):
    """Return an exact game, complete equilibrium, and search metadata."""
    accuracies = PARAMETERS[name]
    game = games.build_game(
        accuracies, games.utility_table(len(accuracies), lambda i, s: int(s == {i})))
    if name == "five":
        equilibria = tuple(n_player.iter_pure_equilibria(game))
        if len(equilibria) != 1:
            raise ArithmeticError("The five-player pure-equilibrium count changed.")
        equilibrium = equilibria[0]
        search = {"exhaustive_pure_enumeration": True, "pure_equilibria": 1}
    else:
        equilibrium = next(n_player.iter_pure_equilibria(game, max_results=1), None)
        if equilibrium is None:
            raise ArithmeticError("The recorded pure equilibrium was not found.")
        search = {"exhaustive_pure_enumeration": False, "max_results": 1}
    if not games.is_equilibrium(game, equilibrium.profile):
        raise ArithmeticError("The complete equilibrium certificate failed.")
    return game, equilibrium, search


def record(name):
    game, equilibrium, search = compute_example(name)
    full = frozenset(game.players)
    stage = games.build_stage(game, full, equilibrium.profile)
    maxima = tuple(max(stage.exits[i, j][i] for j in full - {i})
                   for i in game.players)
    if name == "near-perfect" and not all(value < F(1, 10) for value in maxima):
        raise ArithmeticError("The exact near-perfect successful-hit bound failed.")
    label = lambda i: ascii_uppercase[i]
    return {
        "name": name,
        "accuracies": [str(p) for p in game.p],
        "cyclic_order": "".join(map(label, game.order)),
        "search": search,
        "complete_profile": {
            "".join(label(i) for i in sorted(survivors)): {
                label(i): "pass" if target is None else label(target)
                for i, target in sorted(row.items())
            }
            for survivors, row in sorted(
                equilibrium.profile.items(),
                key=lambda item: (len(item[0]), tuple(sorted(item[0]))))
        },
        "full_population_values_by_initial_shooter": {
            label(i): [str(value) for value in equilibrium.values[full, i]]
            for i in game.players
        },
        "successful_hit_maxima": [str(value) for value in maxima],
        "sum_successful_hit_maxima": str(sum(maxima)),
        "all_maxima_below_one_tenth": all(value < F(1, 10) for value in maxima),
        "complete_equilibrium_verified": True,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", choices=tuple(PARAMETERS))
    parser.add_argument("--json", action="store_true",
                        help="Print exact machine-readable records.")
    args = parser.parse_args(argv)
    names = args.names or tuple(PARAMETERS)
    records = [record(name) for name in names]
    if args.json:
        print(json.dumps(records, indent=2))
        return
    print("Complete stationary pure equilibria; no mixed-uniqueness claim.")
    for result in records:
        print()
        print(result["name"], "accuracies:", ", ".join(result["accuracies"]))
        print("Search:", result["search"])
        for survivors, row in result["complete_profile"].items():
            actions = ", ".join(f"{player}: {target}" for player, target in row.items())
            print(f"  {survivors}: {actions}")
        print("Full-population values by initial shooter:")
        for player, values in result["full_population_values_by_initial_shooter"].items():
            print(f"  {player}: ({', '.join(values)})")
        print("Successful-hit maxima:", ", ".join(result["successful_hit_maxima"]))
        print("Sum of successful-hit maxima:", result["sum_successful_hit_maxima"])
        if result["all_maxima_below_one_tenth"]:
            print("Exact bound: every maximum < 1/10, so their sum < n/10.")
        print("Complete equilibrium verified.")


if __name__ == "__main__":
    main()

