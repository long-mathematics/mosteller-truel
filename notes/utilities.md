# Survivor-set utilities and credible coexistence

The [general utility framework](survivor-utility-framework.md) now gives the
complete recursive stationary-equilibrium conditions for arbitrary
player-specific and survivor-set-dependent utilities, an exact duel
classification, and general evaluation and mixed-stage software. This older
note preserves the explicit history-dependent example below; history is
excluded from the new stationary equilibrium profiles.

For sequential elimination games, the living set decreases and eventually stabilizes at a nonempty set S, even on infinite play. Define the payoff to player i as u_i(S), the utility of this final set. Initially restrict preferences by assigning u_i(S)=0 whenever i is absent, and set u_i({i})=1. Tying all death outcomes is a substantive assumption, not an affine normalization of arbitrary survivor-set utilities. Under these assumptions a truel has nine remaining coordinates: two pairs containing each player and the full set, for each of three players. Assume values in [0,1] unless otherwise specified. Preferences can be weakly decreasing as additional opponents survive. The classical sole-survivor convention is the special case u_i(S)=0 for every nonsingleton S.

The [common coexistence-utility classification](coexistence-utilities.md) now completely resolves the stationary family assigning a common value lambda to coexistence, for distinct positive accuracies and every lambda in [0,1]. It includes all stationary mixed families at the survival-only endpoint. The history-dependent example below is separate background; history is not used in that classification.

## Universal abstention

If u_i(S)=1 whenever i belongs to S, the stationary profile of universal passing is an SPE in every subgame: every living player receives their maximal possible payoff. It is Pareto optimal and, from the initial state, Pareto dominates any sole-survivor outcome lottery (weak dominance for all, strict for at least one). Under this utility, compare against the classical strategy's induced lottery, not against a different utility function.

## An explicit history-dependent example

Use the same hit probabilities and cycle as the classical model. Set u_A(AC)=4/5 and u_C(AC)=17/20. Set each living player's utility of every other pair to 3/5 and of ABC to 1/2. These utilities strictly decrease with the addition of any surviving opponent.

With all players alive, prescribe A targeting B, B targeting C, and C targeting B. In AB and BC duels, both shoot. In an AC duel, both pass until either fires at the other; after any such shot, both shoot forever. This trigger is reset upon entry to the AC duel, regardless of the preceding three-player history.

The punishment duel has the classical optimal shooting continuation. In the cooperative AC duel, the expected utility of a first shot followed by punishment on a miss is 6/13 for A and 10/13 for C. Each is strictly below the respective truce payoff 4/5 or 17/20. Waiting any finite number of rounds before a first shot cannot improve on the truce; randomized stopping rules also cannot improve, by conditioning on the first shot. This verifies the AC subgames against arbitrary deviations.

In the three-player state, the equilibrium continuation vectors are:

- A to move: (9/20,49/100,51/200).
- B to move: (3/10,7/10,0).
- C to move: (5/8,49/200,221/400). The A coordinate here is (1/2)(4/5)+(1/2)(9/20)=5/8.

The first vector sums to more than one, which is allowed because utilities are not exclusive winning probabilities. The B coordinate is (7/10)(7/10)=49/100. C's coordinate at its turn is (1/2)(17/20)+(1/2)(51/200)=221/400.

The acting player's values for pass and the two possible shots are:

| Actor | Pass | First target alphabetically | Second target alphabetically |
|---|---:|---:|---:|
| A | 3/10 | 9/20 (B) | 21/100 (C) |
| B | 49/200 | 1/2 (A) | 7/10 (C) |
| C | 51/200 | 51/400 (A) | 221/400 (B) |

Thus each prescribed action maximizes continuation utility. Against any one player's deviation, the all-alive state is left almost surely: if A or C deviates, B's certain shot removes C whenever B moves while all are alive; if B deviates, A and C repeatedly target B with positive hit probability whenever all remain alive. Conditional on exit, the verified duel equilibria bound all future deviating payoffs. Applying the bounded-supermartingale argument to the three-player stage stopped at its exit, and then using those duel bounds, proves subgame perfection.

This example shows that even strictly decreasing survivor-set utility need not imply the classical policy. It also illustrates why credible history-dependent retaliation can matter: an unconditional stationary AC truce is not an equilibrium when each player strictly prefers sole survival.

