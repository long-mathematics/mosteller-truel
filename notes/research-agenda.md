# Research agenda and status

The [literature review of 6 December 2026](literature-review.md) distinguishes
proved statements in this archive from novelty claims. “Established in this
archive” means that a proof or verified construction is provided here; it
does not mean first established by this project. Earlier truel and
stochastic-game work covers several of the principal ideas.

## Established in this archive

- Arbitrary-player extension with exact complete pure-equilibrium enumeration, global pure stationary best responses against stationary mixed opponents, and a shared whole-game degree-two equilibrium formula. Candidate verification allows arbitrary unilateral behavioral deviations. See [the n-player note](n-player.md).
- Complete fixed-rational-continuation mixed-stage classification with any number of perfect shooters: positive-cycle flow polyhedra and zero-cycle block-flow polytopes retain all off-path incentives, target mixtures, and strict guards. See [the mixed-stage proof](n-player-mixed-stages.md).
- Exact stationary nonexistence in a truel with positive distinct imperfect accuracies, own sole survival strictly best, every utility in [0,1], and every nonsingleton payoff zero. The obstruction embeds into every n >= 3. A symmetric cyclic-preference family is completely classified into full-shooting, partial-shooting, and nonexistence regimes. See [the proof and certificate](n-player-nonexistence.md).
- A weighted convex-separation criterion guaranteeing a stationary stage extension with at least two active shooters for arbitrary finite continuation and coexistence payoffs. The existing baseline strict-sum criterion is a special case. Universal passing and common-interest utilities also give constructive existence results for every finite player count.
- Exact complete baseline equilibria for five- and six-player examples, including exhaustive pure uniqueness in the stated five-player example. A near-perfect five-player equilibrium disproves the general extension of the former sufficient sum bound; it is not an equilibrium nonexistence example. Full example policies and rotated-start values are published as exact JSON.
- Complete recursive stationary-equilibrium framework for arbitrary finite player-specific and survivor-set-dependent utilities, including preferences of eliminated players. The exact all-pass, single-active, and multiple-active cases cover arbitrary positive accuracies and arbitrary unilateral deviations; see [the general framework](survivor-utility-framework.md).
- Complete arbitrary-utility duel classification, including every stationary mixed family, all preference ties, and a necessary-and-sufficient strict-preference obstruction to stationary existence; see [the general duel note](general-utility-duels.md).
- Stationary existence through four players with positive distinct accuracies for arbitrary nonsingleton utility tables whenever singleton preferences are a positive affine copy of sole-survivor utility. Every robustly terminating baseline equilibrium persists; this does not assert that every peaceful lower-continuation selection extends.
- A complete polynomial description of the full stationary equilibrium correspondence, now implemented as a shared quadratic system with optional symbolic utilities. Exact algebraic profile evaluation and verification complement the Fraction-based core. Explicit strict guards handle permanent-passing deviations.
- Exact supporting utility regions for fixed stationary profiles: 21 permanent-deviation inequalities for a truel and 76 for four players, before removing redundancies. This gives a finite polyhedral description of preference changes that preserve a specified equilibrium.
- An exact survivor-identity example in which a credible peaceful pair changes the weakest player's action; the selected continuation has a unique stationary truel extension even allowing mixtures.
- Complete two-player stationary equilibrium classification for sole-survivor utility, including exact values and accuracy boundary cases; see [the duel note](duel.md).
- Complete stationary three-player classification for distinct positive accuracies and fixed cyclic order under sole-survivor utility: the two stronger players shoot each other, and an explicit comparison determines the weakest player's action or indifference mixture; see [the stationary truel note](stationary-truel.md).
- Exact enumeration of all pure stationary equilibria for arbitrary specified positive accuracies, including ties, and an exact test of specified stationary mixed profiles. These statements do not assert an explicit enumeration of every mixed family at tied accuracies.
- Complete stationary mixed-equilibrium classification for common coexistence utility between 0 and 1, with distinct positive accuracies: below 1 the baseline equilibria persist and all-three passing appears at an explicit threshold; at 1 the classification covers every peaceful/fighting duel selection and all perfect-accuracy exceptions. See [the coexistence note](coexistence-utilities.md).
- Exact survival-only pure-equilibrium counts: 32 with all accuracies imperfect, or 35 with one perfect shooter, each increasing by one at the baseline weakest-player indifference boundary. Complete profiles include all duel prescriptions. Pareto efficiency in every survivor state uniquely selects universal passing.
- Four-player sole-survivor stationary existence for every lower-truel equilibrium selection, proved by a strict successful-hit bound, an exact Bernstein positivity certificate, and a perturbed-equilibrium limit.
- Complete constructive four-player stationary mixed classification through 81 one-parameter flow-polyhedron families. Indifferent lower truels remain explicit affine-value selectors; at most three can occur simultaneously. The optional exact solver projects the cycle parameter for fixed rational selectors, retaining continua, target ties, algebraic points, and perfect-accuracy boundaries. See [the four-player note](four-player.md).
- Exact four-player examples with a weakest-target equilibrium unique among all stationary profiles; an open parameter region with two pure equilibria and one mixed equilibrium; and a complete target-mixture segment. These results do not assert universal pure-equilibrium existence.
- Exact classical stationary SPE and verification against arbitrary history-dependent unilateral deviations.
- Initial-state and rotated-start equilibrium winning probabilities.
- Survivor-set utility formalization and coexistence equilibrium under survival-only utilities.
- A strictly decreasing utility example with credible history-dependent coexistence and a different initial action.

## Directions requiring further work

1. Implement joint quantifier elimination or other exact projection of lower-equilibrium selectors and utility parameters from the shared quadratic whole-game formula. The implemented flow solver fully projects one stage with fixed rational lower continuations, including multiple perfect shooters; algebraic continuation inputs are supported by the formula compiler and verifier, but not yet by flow projection. Develop simpler closed-form regions and more efficient representations where the complete general description is too large. Zero accuracies remain outside the general multiplayer engine, although the arbitrary-utility duel note classifies their boundary.
2. Characterize all history-dependent SPE using self-generating continuation-payoff sets with a valid infinite-play/transversality condition. Determine whether classical outcome or behavioral uniqueness holds; strict optimality relative to one continuation does not establish this.
3. Use the now-proved survivor-utility framework to study equilibrium selection, Pareto frontiers, and interpretable subfamilies of the nine normalized truel coordinates or 28 normalized four-player coordinates. Death-indifference and own sole-survival utility 1 restrict preferences; they are not merely a normalization of arbitrary survivor-set utilities. Study how equilibrium sets change when peaceful lower continuations become credible, and seek concise phase diagrams beyond the fully resolved fighting-duel truel subclass.
4. Resolve within this project universal stationary existence for arbitrary player count under the sole-survivor baseline with passing permitted, while first checking the closest older literature. No inspected source settles the exact question, but this is not a verified literature-wide open problem: Zeephongsekul's 1991 chapter and Kilgour's thesis remain incompletely accessible. The former is described as discounted by Kehagias (2023). The arbitrary-utility nonexistence theorem does not settle the restricted baseline. The four-player strict-sum proof mechanism fails at five players, although exact equilibria exist in the displayed examples. Seek stronger sufficient conditions or a baseline counterexample after that comparison. For four players, universal pure-equilibrium existence, simpler global parameter regions, and bounds on the number of partially firing players also remain questions in this project.
5. Distinguish finite shot horizons from repeated independent truels. Investigate convergence of equilibrium payoff sets and strategies as horizons grow, with strategy class, utility aggregation, information, and topology specified. Nonconvergence is a research question, not an established impossibility theorem.
6. Compare sequential, random-shooter, and simultaneous-shot models. In simultaneous models an empty final survivor set may occur, unlike the sequential model studied here.

## Provenance and literature position

This repository reconstructs mathematical material from research discussions in July 2026, including earlier questions about strategy classes and repeated games. No private correspondence or transcripts are reproduced. The classical puzzle is from Frederick Mosteller, *Fifty Challenging Problems in Probability with Solutions*. The relevant Amengual–Toral review is [arXiv:math/0606181](https://arxiv.org/abs/math/0606181); the previously recorded physics/0606181 identifier was unrelated.

The [detailed audit](literature-review.md) and [bibliography](../references.bib)
now document the principal predecessors and remaining access gaps. Kilgour
(1975, 1977) is central to sequential and generalized truels; Knuth and
Kilgour–Brams explicitly distinguish utility objectives and survivor
preferences. Solan–Vieille (2003) supplies the smaller-game stopping
reduction. General mean-payoff and MDP methods underlie algebraic
verification, and the perfect-shot cyclic obstruction is already known.

Mastrakoulis and Kehagias, *Static Nuel Games with Terminal Payoff*
(2025 chapter; [2024 preprint](https://arxiv.org/abs/2409.01681)),
Proposition 4.2 and Algorithm 3, prove constructive pure stationary
existence for arbitrary player count with mandatory shooting. That
theorem does not directly resolve item 4. Zeephongsekul (1991) is an
earlier all-n source whose precise assumptions still require inspection.
No novelty claim is made for the results in this archive.
