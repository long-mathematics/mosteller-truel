# Classical sequential truel

## Rules

Players A, B, C have independent hit probabilities 3/10, 1, 1/2, respectively. They act in the fixed cyclic order A, B, C, skipping eliminated players. A living player may pass (deliberately miss) or target any other living player. A successful shot removes its target. Histories and outcomes are public; randomizations are allowed. The game ends at one survivor, who receives 1; all others receive 0. On infinite play, all receive 0. There is no time discount or ammunition constraint.

## Proposition

The stationary profile in which A passes in the three-player state, B targets C, C targets B, and all players shoot in every duel is a subgame-perfect equilibrium against arbitrary behavioral unilateral deviations.

For a duel between i and j with positive hit probabilities p_i,p_j, let D = p_i+p_j-p_i p_j. When both shoot, i's winning probability is p_i/D when i moves first and (1-p_j)p_i/D when j moves first. The geometric series gives these values, and shooting is optimal: the gain over passing is p_i times (1 minus the value after a miss). For AC, the values for A are 6/13 when A moves first and 3/13 when C moves first; for C they are 7/13 when A moves first and 10/13 when C moves first.

In the three-player state, the equilibrium continuation payoff vectors in A,B,C coordinate order are:

| Next shooter | A | B | C |
|---|---:|---:|---:|
| A | 3/10 | 7/10 | 0 |
| B | 3/10 | 7/10 | 0 |
| C | 99/260 | 91/260 | 70/260 |

A and B states have the same equilibrium vector because A passes and B certainly eliminates C; A then shoots first in the AB duel. From C's turn, a hit on B (probability 1/2) leads to the AC duel with A first; a miss returns to A's three-player turn.

The three-player Bellman inequalities, expressed as the acting player's payoff from each action followed by the stated profile, are:

| Actor | Pass | Target first other player alphabetically | Target second other player alphabetically |
|---|---:|---:|---:|
| A | 3/10 | 363/1300 (B) | 21/100 (C) |
| B | 91/260 | 1/2 (A) | 7/10 (C) |
| C | 0 | 0 (A) | 7/26 (B) |

For example, A targeting B gives (3/10)(3/13)+(7/10)(3/10)=363/1300. All three prescribed actions are strict maximizers in the three-player state.

## Verification against arbitrary deviations

Fix a player i and let V_i(s) be the above equilibrium continuation value at each state s, including terminal payoffs. Keep the other players' stationary strategies fixed and allow i any history-dependent randomized deviation. Conditional on the public history, the Bellman inequalities imply that V_i(S_t) is a bounded nonnegative supermartingale (freeze terminal states). Hence E[V_i(S_t)] <= V_i(S_0). On any terminating trajectory it eventually equals the realized payoff; on nonterminating trajectories the stipulated payoff is zero, which is at most liminf V_i(S_t). Fatou's lemma yields E[payoff] <= V_i(S_0). Under the prescribed profile absorption occurs almost surely, and the values were computed exactly. The argument starts at every public history, proving subgame perfection.

The initial vector for order A,B,C is (3/10,7/10,0). Starting at C in the same cyclic order, equivalently C,A,B, gives (99/260,91/260,70/260). These statements establish an SPE; strict inequalities relative to this continuation do not by themselves prove uniqueness among all history-dependent SPE.
