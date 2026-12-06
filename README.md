# Mosteller's truel and stochastic elimination games

Research program on sequential truels, survivor-set utilities, equilibrium verification, and extensions to multiplayer elimination games.

The current starting model assigns utility 1 to being the sole survivor and 0 to every other outcome, including infinite coexistence. The first classification uses stationary strategies, beginning with the two-player duel and then the three-player game, with known positive accuracies and a fixed cyclic firing order.

## Contents

- [Two-player duel: complete stationary solution](notes/duel.md): uniqueness with stationary randomization, exact winning probabilities, verification of complete deviations, and accuracy boundary cases.
- [Classical model and exact equilibrium proof](notes/classical.md): all subgames, arbitrary unilateral behavioral deviations, and corrected firing-order probabilities.
- [Survivor-set utilities](notes/utilities.md): a precise infinite-play convention, coexistence equilibrium, and an explicit nonstationary equilibrium with credible retaliation.
- [Research agenda and provenance](notes/research-agenda.md): stationary versus history-dependent equilibria, multiplayer and repeated games, and limitations of the recovered material.
- `tests/test_duel.py` and `tests/test_classical.py`: exact rational checks of the duel solution and the classical and utility examples, executable with Python's standard library.

Run `python -m unittest discover -s tests -v` from the repository root.

The notes distinguish mathematical proofs from research questions; no novelty or peer-review claim is made. The classical problem is due to Frederick Mosteller. The initial archive reconstructs technical results from the July 2026 research discussions rather than reproducing their transcripts; subsequent notes develop the explicitly stated baseline model.

## License

MIT, consistent with the intended long-mathematics repository convention. See LICENSE.
