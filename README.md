# Mosteller's truel and stochastic elimination games

Research program on sequential truels, survivor-set utilities, equilibrium verification, and extensions to multiplayer elimination games.

## Contents

- [Classical model and exact equilibrium proof](notes/classical.md): all subgames, arbitrary unilateral behavioral deviations, and corrected firing-order probabilities.
- [Survivor-set utilities](notes/utilities.md): a precise infinite-play convention, coexistence equilibrium, and an explicit nonstationary equilibrium with credible retaliation.
- [Research agenda and provenance](notes/research-agenda.md): stationary versus history-dependent equilibria, multiplayer and repeated games, and limitations of the recovered material.
- `tests/test_classical.py`: exact rational Bellman certificates for the classical and utility examples, executable with Python's standard library.

Run `python -m unittest discover -s tests -v` from the repository root.

The notes distinguish mathematical proofs from research questions; no novelty or peer-review claim is made. The classical problem is due to Frederick Mosteller. This archive reconstructs technical results from the July 2026 research discussions rather than reproducing their transcripts.

## License

MIT, consistent with the intended long-mathematics repository convention. See LICENSE.
