# Mosteller's truel and stochastic elimination games

Research program on sequential truels, survivor-set utilities, equilibrium verification, and extensions to multiplayer elimination games.

The baseline assigns utility 1 to being the sole survivor and 0 to every other outcome, including infinite coexistence. The research now also classifies the full common-coexistence-utility family: utility 1 for sole survival, a parameter between 0 and 1 for survival with others, and 0 for death. The complete mixed-equilibrium theorems use positive, pairwise distinct accuracies, a fixed cyclic firing order, and stationary strategies in the survivor set and next shooter.

## Contents

- [Two-player duel: complete stationary solution](notes/duel.md): uniqueness with stationary randomization, exact winning probabilities, verification of complete deviations, and accuracy boundary cases.
- [Three-player stationary classification](notes/stationary-truel.md): explicit action rules for distinct positive accuracies, both cyclic orientations, exact indifference boundaries, and a finite test that also handles tied accuracies.
- [Coexistence utilities and the survival-only endpoint](notes/coexistence-utilities.md): the exact coexistence threshold, all stationary mixed families for every selection of duel continuations, perfect-accuracy exceptions, exact pure-equilibrium counts, and Pareto selection.
- [Exact coexistence solver](coexistence.py): evaluates common coexistence utilities and enumerates all pure equilibria, including all eight duel selections at survival-only utility; [new tests](tests/test_coexistence.py) independently compare the classification with complete deviations.
- [Exact truel solver](truel.py): lists every pure stationary equilibrium for specified positive accuracies and reports exact winning probabilities; also evaluates stationary mixtures.
- [Classical model and exact equilibrium proof](notes/classical.md): all subgames, arbitrary unilateral behavioral deviations, and corrected firing-order probabilities.
- [Survivor-set utilities](notes/utilities.md): a precise infinite-play convention, coexistence equilibrium, and an explicit nonstationary equilibrium with credible retaliation.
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

The notes distinguish mathematical proofs from research questions; no novelty or peer-review claim is made. The classical problem is due to Frederick Mosteller. The initial archive reconstructs technical results from the July 2026 research discussions rather than reproducing their transcripts; subsequent notes develop the explicitly stated baseline model.

## License

MIT, consistent with the intended long-mathematics repository convention. See LICENSE.
