# Research agenda and status

## Established in this archive

- Complete two-player stationary equilibrium classification for sole-survivor utility, including exact values and accuracy boundary cases; see [the duel note](duel.md).
- Complete stationary three-player classification for distinct positive accuracies and fixed cyclic order under sole-survivor utility: the two stronger players shoot each other, and an explicit comparison determines the weakest player's action or indifference mixture; see [the stationary truel note](stationary-truel.md).
- Exact enumeration of all pure stationary equilibria for arbitrary specified positive accuracies, including ties, and an exact test of specified stationary mixed profiles. These statements do not assert an explicit enumeration of every mixed family at tied accuracies.
- Exact classical stationary SPE and verification against arbitrary history-dependent unilateral deviations.
- Initial-state and rotated-start equilibrium winning probabilities.
- Survivor-set utility formalization and coexistence equilibrium under survival-only utilities.
- A strictly decreasing utility example with credible history-dependent coexistence and a different initial action.

## Directions requiring further work

1. Extend the stationary classification beyond the solved sole-survivor, distinct-positive-accuracy baseline: classify all mixed families at tied accuracies, handle zero accuracies with their nonunique duel continuations, and then introduce more flexible utilities. Pure stationary policies are finite in number; for any fixed policy the induced finite Markov chain gives the final survivor-set distribution via recurrent classes. For sole-survivor utility, actual nonnegative continuation values plus all action inequalities suffice by the recorded Fatou argument. For arbitrary coexistence utilities, nonabsorbing classes and complete unilateral deviations require an additional justification.
2. Characterize all history-dependent SPE using self-generating continuation-payoff sets with a valid infinite-play/transversality condition. Determine whether classical outcome or behavioral uniqueness holds; strict optimality relative to one continuation does not establish this.
3. Determine sharp conditions on the nine normalized utility coordinates for the classical profile, coexistence, and other equilibrium outcomes. Earlier exploratory sufficient-condition and general-equilibrium claims have not been fully recovered or audited and are not asserted here.
4. Extend to n-player stochastic elimination games, including explicit state/action complexity, structural restrictions, and possible implicit alliances.
5. Distinguish finite shot horizons from repeated independent truels. Investigate convergence of equilibrium payoff sets and strategies as horizons grow, with strategy class, utility aggregation, information, and topology specified. Nonconvergence is a research question, not an established impossibility theorem.
6. Compare sequential, random-shooter, and simultaneous-shot models. In simultaneous models an empty final survivor set may occur, unlike the sequential model studied here.

## Provenance and bibliography leads

This repository reconstructs mathematical material from research discussions in July 2026, including earlier questions about strategy classes and repeated games. No private correspondence or transcripts are reproduced. The classical puzzle is from Frederick Mosteller, *Fifty Challenging Problems in Probability with Solutions*. The prior research materials also identified arXiv:physics/0606181 (https://arxiv.org/abs/physics/0606181) as relevant literature on truels. Bibliographic details and priority comparisons require independent literature review. No novelty claim is made for the mathematical results here.
