# Mosteller's truel and stochastic elimination games

Research program on sequential truels, survivor-set utilities, equilibrium verification, and extensions to multiplayer elimination games.

The baseline assigns utility 1 to being the sole survivor and 0 to every other outcome, including infinite coexistence. The research now develops arbitrary player-specific and survivor-set-dependent utilities, assigning a payoff to every eventual nonempty survivor set. Equilibrium strategies use only the survivor set and next shooter; verification allows arbitrary unilateral deviations.

The baseline duel and distinct-accuracy truel classifications, the full common-coexistence family, and the four-player sole-survivor existence theorem remain available. The broader framework now includes arbitrary-player pure equilibrium enumeration, global best responses, a whole-game quadratic equilibrium certificate, and a complete mixed-stage flow solver for fixed rational lower continuations. Positive accuracies may be tied and may include several perfect shooters.

Stationary existence continues to hold through four players with positive distinct accuracies whenever each player strictly prefers winning to a common payoff for every other singleton winner, regardless of the values assigned to larger survivor sets. Fully unrestricted preferences can prevent stationary equilibrium already in a duel. More strongly, a truel can have no stationary equilibrium even when own sole survival is everyone's strictly best outcome, all utilities lie in [0,1], and every draw is worth zero. The exact obstruction embeds into every larger player count.

The arbitrary-player characterization does not imply universal existence. A weighted separation criterion and common-interest utilities give useful general existence theorems. The sole-survivor baseline with passing is verified in exact five- and six-player examples; a universal existence theorem for that baseline at arbitrary player count remains unsettled in this project.

The [literature review](notes/literature-review.md), dated 6 December 2026, maps these results to earlier truel and stochastic-game work. Utility distinctions, survivor-identity preferences, recursive stopping-game reductions, and stationary nonexistence have established antecedents. Exact overlap for several specialized classifications remains unverified, especially where older full texts are unavailable. “Unsettled in this project” is not a literature-wide open-problem claim.

## Contents

- [Literature review](notes/literature-review.md) and [43-entry bibliography](references.bib): source-by-source coverage, theorem locators, access limitations, and result-by-result research positioning.
- [Arbitrary-player extension](notes/n-player.md): complete recursive characterization, exact algorithms, quadratic whole-game formulation, general existence criteria, complexity counts, and five- and six-player examples.
- [Nonexistence with own sole survival strictly best](notes/n-player-nonexistence.md): a complete cyclic-utility phase diagram, a distinct-accuracy counterexample, embedding into every larger game, and the weighted-separation existence proof.
- [General pure solver and global best responses](n_player.py): lazy enumeration of complete consistent pure MPE and a pure stationary best response against any rational stationary opponents.
- [Whole-game algebraic certificates](n_player_mixed.py): exact rational/algebraic evaluation, fixed-stage formulas, shared quadratic whole-game formulas, and symbolic utility parameters.
- [Complete mixed-stage solver](n_player_mixed_stage.py) and [block-flow proof](notes/n-player-mixed-stages.md): all fixed-rational-continuation equilibria, including several perfect shooters and off-path incentives.
- [Executable multiplayer examples](examples/n_player_examples.py) and [complete exact output](examples/n_player_equilibria.json): full policies and values for every initial shooter in five- and six-player games.
- [General survivor-utility framework](notes/survivor-utility-framework.md): utility hierarchy, complete recursive equilibrium conditions, exact mixed support systems, robustness and nonexistence, universal peace, and Pareto distinctions.
- [Arbitrary-utility duels](notes/general-utility-duels.md): every stationary mixed equilibrium, all preference ties, and an exact necessary-and-sufficient nonexistence criterion.
- [General utility engine](survivor_utilities.py): exact eventual-survivor distributions, full payoff vectors including eliminated-player preferences, complete deviation certificates, and pure stage enumeration.
- [Single-cycle mixed solver](survivor_utility_mixed.py): the earlier fixed-rational-continuation interface for at most one perfect shooter, including the strict infinite-play conditions omitted by ordinary one-step checks.
- [Utility regions](survivor_utility_regions.py): the complete linear inequalities in utility coordinates supporting a fixed stationary profile; 21 checks for a truel and 76 for four players.
- [Two-player duel: complete stationary solution](notes/duel.md): uniqueness with stationary randomization, exact winning probabilities, verification of complete deviations, and accuracy boundary cases.
- [Three-player stationary classification](notes/stationary-truel.md): explicit action rules for distinct positive accuracies, both cyclic orientations, exact indifference boundaries, and a finite test that also handles tied accuracies.
- [Coexistence utilities and the survival-only endpoint](notes/coexistence-utilities.md): the exact coexistence threshold, all stationary mixed families for every selection of duel continuations, perfect-accuracy exceptions, exact pure-equilibrium counts, and Pareto selection.
- [Exact coexistence solver](coexistence.py): evaluates common coexistence utilities and enumerates all pure equilibria, including all eight duel selections at survival-only utility; [new tests](tests/test_coexistence.py) independently compare the classification with complete deviations.
- [Four-player existence and classification](notes/four-player.md): all stationary equilibria through exact flow polyhedra, lower-continuation boundaries, generic mixed equilibria, and a verified existence proof.
- [Four-player exact core](four_player.py) and [optional mixed solver](four_player_mixed.py): complete pure enumeration, mixed certificates, and exact scalar projection for fixed rational lower continuations.
- [Four-player existence certificate](certificates/four_player_existence.py): a standard-library proof of the strict positivity estimate used in the existence theorem.
- [Exact truel solver](truel.py): lists every pure stationary equilibrium for specified positive accuracies and reports exact winning probabilities; also evaluates stationary mixtures.
- [Classical model and exact equilibrium proof](notes/classical.md): all subgames, arbitrary unilateral behavioral deviations, and corrected firing-order probabilities.
- [Earlier survivor-set utility example](notes/utilities.md): an explicit nonstationary equilibrium with credible retaliation, separate from the stationary framework.
- [Research agenda and provenance](notes/research-agenda.md): stationary versus history-dependent equilibria, multiplayer and repeated games, and limitations of the recovered material.
- `tests/test_duel.py`, `tests/test_truel.py`, and `tests/test_classical.py`: exact rational checks of the duel and truel classifications and the classical and utility examples, executable with Python's standard library.

Run `python -m unittest discover -s tests -v` from the repository root.

## Compute strategies for given accuracies

```bash
python truel.py 3/10 1 1/2 --order ABC
```

The three accuracies always refer to A, B, and C. The order gives both the fixed cyclic order and the initial shooter. Fractions and decimal strings are evaluated exactly. The solver lists all pure stationary equilibria, including multiplicity at indifference boundaries and tied accuracies. For distinct accuracies, it also gives the closed-form classification and identifies any continuum of weakest-player mixtures.

The CLI excludes zero accuracies, whose duel continuations are not uniquely fixed. At tied positive accuracies the solver lists all pure equilibria and can verify specified mixed profiles; it does not claim to enumerate every mixed equilibrium family.

## Add utility for coexistence

For Mosteller's accuracies, the coexistence threshold is 7/10. At that value the original equilibrium and all-three passing coexist, with shooting in every duel:

~~~bash
python coexistence.py 3/10 1 1/2 --coexistence 7/10
~~~

At survival-only utility, the solver enumerates all eight valid duel-continuation selections and finds 35 complete pure stationary equilibria:

~~~bash
python coexistence.py 3/10 1 1/2 --coexistence 1
~~~

A selection of peaceful duels can be fixed explicitly:

~~~bash
python coexistence.py 1/4 1/2 3/4 --coexistence 1 --peaceful AB,AC
~~~

The survival-only note gives every stationary mixed family, including the extra families when a perfect shooter eliminates a threat before it can act. All-three passing gives the Pareto-undominated payoff vector (1,1,1); requiring Pareto efficiency also in every duel uniquely selects universal passing.

## Four-player strategies

The core uses exact rational arithmetic and the Python standard library:

~~~bash
python four_player.py 1/4 1/2 3/4 1
python four_player.py 4/5 3/4 7/10 9/10 --mix A=15185/19988,D=290/1323
python certificates/four_player_existence.py
~~~

For the second parameter vector there are exactly two pure stationary equilibria and one genuinely mixed equilibrium. The optional mixed solver describes the entire set, including continuous target-mixture families and algebraic parameter values:

~~~bash
python -m pip install -r requirements-optional.txt
~~~

~~~python
import four_player
from four_player_mixed import equilibrium_cells

game = four_player.build_game(("4/5", "3/4", "7/10", "9/10"))
for cell in equilibrium_cells(game):
    print(cell.lower, cell.upper, cell.vertices)
~~~

Each cell retains every vertex of its flow polytope; arbitrary convex combinations recover all equilibria in that fiber. Cells can overlap and should not be counted as distinct equilibria. At lower-truel indifference boundaries, the full mathematical classification varies the explicit continuation selectors; the optional program projects the remaining scalar parameter for a fixed rational selector choice.

## Arbitrary-player games

The same physical rules and utility table work for any finite number of players. Enumerate complete pure equilibria and compute a global unilateral best response with exact fractions:

~~~python
import survivor_utilities as games
from n_player import iter_pure_equilibria, best_response

accuracies = ("1/5", "2/5", "3/5", "4/5", "1")
utilities = games.utility_table(5, lambda i, S: int(S == frozenset((i,))))
game = games.build_game(accuracies, utilities)
equilibrium = next(iter_pure_equilibria(game, max_results=1))
assert games.is_equilibrium(game, equilibrium.profile)
response = best_response(game, equilibrium.profile, "A")
assert all(gain == 0 for gain in response.gains.values())
~~~

The enumerator preserves one shared policy on every lower survivor set. Omitting `max_results` and exhausting the iterator enumerates every pure complete equilibrium. A truncated search does not establish uniqueness, and an empty pure search does not rule out mixed equilibria.

~~~bash
python examples/n_player_examples.py
python examples/n_player_examples.py --json
python certificates/cyclic_nonexistence.py
~~~

For the five-player example above, exhaustive enumeration gives exactly one complete pure MPE. Its full-population actions are A passing, B shooting E, C shooting B, D shooting E, and E shooting D. The executable also verifies a six-player equilibrium and a near-perfect five-player example where the sufficient four-player sum bound fails even though an equilibrium exists.

For exact mixed and preference calculations:

~~~python
from n_player_mixed import compile_game
from n_player_mixed_stage import solve_stage

system = compile_game(game)
assert system.contains(equilibrium.profile)
preference_system = compile_game(game, symbolic_utilities=True)
# preference_system.formula keeps every utility entry symbolic.
~~~

`solve_stage` classifies all stationary mixtures after smaller-state continuations have been fixed. The whole-game compiler shares those smaller values across all parents and produces exact degree-two polynomial conditions, with explicit infinite-play guards. It checks exact algebraic candidates but does not itself perform general quantifier elimination.

## Player-specific and survivor-set-dependent utility

Provide one payoff vector for every nonempty eventual survivor set, including outcomes in which a player has been eliminated. The core accepts arbitrary rational utilities and positive accuracies, including ties and several perfect shooters.

This example rewards A and C for surviving together. AC therefore has a credible peaceful continuation:

~~~python
import survivor_utilities as games

utilities = games.utility_table(
    3,
    lambda i, S: int(i in S and (len(S) == 1 or S == frozenset((0, 2)))),
)
game = games.build_game(("1/4", "1/2", "3/4"), utilities)
lower = {
    "AB": ("B", "A"),
    "AC": (None, None),
    "BC": ("C", "B"),
}
stage = games.build_stage(game, "ABC", lower)
equilibria = games.pure_stage_equilibria(stage)
profile = {**lower, "ABC": equilibria[0].profile}

assert games.is_equilibrium(game, profile)
print(games.evaluate(game, profile)[frozenset((0, 1, 2)), 0])
# (Fraction(109, 145), Fraction(36, 145), Fraction(17, 29))
~~~

The equilibrium is A shooting B, B shooting C, and C shooting B. The exact mixed solver also proves uniqueness for these selected lower continuations:

~~~python
from n_player_mixed_stage import solve_stage

solution = solve_stage(stage)
assert solution.all_pass is None
for cell in solution.cells:
    print(cell.profile(cell.sample_parameter))
~~~

Unlike the baseline, general utility cells can exclude some boundary faces. Their vertices describe the closed polytope; the stored strict guards determine which convex combinations are equilibria. The default profile uses the admissible barycenter. If several perfect shooters fire fully, independent first-hit flow blocks preserve their separate off-path incentives. The older `survivor_utility_mixed.py` interface remains available for stages with at most one perfect shooter.

To obtain every utility table supporting a fixed complete strategy:

~~~python
from survivor_utility_regions import utility_region

region = utility_region(game, profile)
assert len(region.inequalities) == 21
assert region.contains(game.utilities)
~~~

All core calculations and utility-region coefficients use exact fractions. The optional mixed solver may return exact algebraic probabilities; `n_player_mixed.evaluate` and its certificate checkers evaluate these without rounding. Stage-level flow projection fixes the rational lower-state continuations supplied to it. The whole-game polynomial compiler permits shared lower selectors and symbolic utility parameters, but simultaneous general quantifier elimination is not implemented.

The notes distinguish mathematical proofs from research questions; no novelty or peer-review claim is made. The classical problem is due to Frederick Mosteller. The initial archive reconstructs technical results from the July 2026 research discussions rather than reproducing their transcripts; subsequent notes develop the explicitly stated baseline model.

## License

MIT, consistent with the intended long-mathematics repository convention. See LICENSE.
