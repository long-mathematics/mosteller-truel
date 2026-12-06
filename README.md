# Mosteller's truel and stochastic elimination games

Research program on sequential truels, survivor-set utilities, equilibrium verification, and extensions to multiplayer elimination games.

The current starting model assigns utility 1 to being the sole survivor and 0 to every other outcome, including infinite coexistence. The first classification uses stationary strategies, beginning with the two-player duel and then the three-player game, with known positive accuracies and a fixed cyclic firing order.

## Contents

- [Two-player duel: complete stationary solution](notes/duel.md): uniqueness with stationary randomization, exact winning probabilities, verification of complete deviations, and accuracy boundary cases.
- [Three-player stationary classification](notes/stationary-truel.md): explicit action rules for distinct positive accuracies, both cyclic orientations, exact indifference boundaries, and a finite test that also handles tied accuracies.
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

The notes distinguish mathematical proofs from research questions; no novelty or peer-review claim is made. The classical problem is due to Frederick Mosteller. The initial archive reconstructs technical results from the July 2026 research discussions rather than reproducing their transcripts; subsequent notes develop the explicitly stated baseline model.

## License

MIT, consistent with the intended long-mathematics repository convention. See LICENSE.
