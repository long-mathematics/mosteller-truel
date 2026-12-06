# Alternating duels with arbitrary survivor-set utilities

This note gives the complete stationary mixed-equilibrium classification for
the two-player continuation games in the broader survivor-set framework. The
proofs are direct consequences of the specified model; no novelty claim is
made. They also show why stationary equilibrium existence cannot be assumed
for unrestricted utilities.

The [literature review](literature-review.md) compares this precise
alternating, undiscounted model with terminal-payoff and discounted duel
papers. Section 5 below already identifies the perfect-accuracy
nonexistence example with a known stopping game; the complete
arbitrary-utility classification has not been cleared for novelty.

## 1. Model and notation

Players 1 and 2 alternate turns. On a turn, a player either shoots the other
player or passes. Accuracies satisfy

\[
0<p_1,p_2\leq 1.
\]

They need not be distinct. Shots are independent, a successful shot eliminates
its target, and there is no discount or automatic stopping after passes.

Write the three possible survivor-set utilities of player \(i\), with
\(j\ne i\), as

\[
W_i=u_i(\{i\}),\qquad
L_i=u_i(\{j\}),\qquad
C_i=u_i(\{1,2\}).
\]

Here \(L_i\) is the payoff when the other player survives alone. It is not
assumed to be zero, or smaller than \(W_i\). The payoff \(C_i\) applies if
neither player is ever eliminated, even if infinitely many unsuccessful shots
occur. All six utilities can be arbitrary finite real numbers.

A stationary behavioral strategy specifies a shooting probability
\(s_i\in[0,1]\) on every turn while both players are alive. Set

\[
h_i=p_i s_i,\qquad D=h_1+h_2-h_1h_2.
\]

A stationary Markov-perfect equilibrium must be optimal from both possible
next-shooter states. The equilibrium profiles classified below are stationary;
the verification allows arbitrary unilateral behavioral deviations, including
history-dependent ones.

## 2. Actual values

If \(s_1=s_2=0\), the actual payoff vector is \((C_1,C_2)\). This value must
be assigned directly: the Bellman equations for the closed passing cycle do
not determine it.

If at least one player has positive shooting probability, then \(D>0\) and
an elimination occurs almost surely. From player \(i\)'s own turn, that
player's probability of being the sole survivor is \(h_i/D\); from player
\(j\)'s turn it is \((1-h_j)h_i/D\). Consequently

\[
V_i^i=L_i+(W_i-L_i)\frac{h_i}{D},
\qquad
V_i^j=L_i+(W_i-L_i)\frac{(1-h_j)h_i}{D}.
\tag{1}
\]

These are expected utilities, not generally winning probabilities. In
particular their sum across players need not be one.

## 3. Complete best-response correspondence

Let \(\Delta_i=W_i-L_i\) and \(\Gamma_i=W_i-C_i\).

### Theorem 1

Against a stationary opponent, the stationary strategies that are best
responses from both turn states are precisely:

| Opponent's strategy | Condition | Player \(i\)'s stationary best responses |
|---|---|---|
| \(s_j>0\) | \(\Delta_i>0\) | \(s_i=1\) |
| \(s_j>0\) | \(\Delta_i=0\) | every \(s_i\in[0,1]\) |
| \(s_j>0\) | \(\Delta_i<0\) | \(s_i=0\) |
| \(s_j=0\) | \(\Gamma_i>0\) | every \(s_i\in(0,1]\) |
| \(s_j=0\) | \(\Gamma_i=0\) | every \(s_i\in[0,1]\) |
| \(s_j=0\) | \(\Gamma_i<0\) | \(s_i=0\) |

Each listed strategy is optimal even against complete unilateral
history-dependent deviations.

### Proof

First suppose \(h_j>0\). Under every strategy of player \(i\), failure to
reach a singleton through \(k\) turns of player \(j\) requires all \(k\)
of that player's lethal attempts to fail. Its probability is at most
\((1-h_j)^k\), which tends to zero. Thus coexistence has probability zero
under every deviation, and only \(W_i,L_i\) matter.

For stationary \(s_i\), differentiating the own-turn winning probability
gives

\[
\frac{\partial}{\partial h_i}
\frac{h_i}{h_i+h_j-h_i h_j}
=\frac{h_j}{(h_i+h_j-h_i h_j)^2}>0.
\tag{2}
\]

If \(\Delta_i>0\), this proves that full shooting is the unique
stationary best response from the own-turn state. To verify it against all
deviations, set \(h_i=p_i\) in (1). At player \(i\)'s turn, the
prescribed shot preserves the candidate expected value; passing lowers it by

\[
\Delta_i\frac{p_i h_j}{p_i+h_j-p_i h_j}>0.
\]

The opponent's turn also preserves the candidate expected value. The bounded
candidate-value process is therefore a supermartingale under every unilateral
deviation. Absorption under all deviations was already established, so bounded
convergence bounds the deviating payoff by the prescribed value.

If \(\Delta_i<0\), passing guarantees the maximal possible terminal
payoff \(L_i\); any positive stationary shooting probability gives a
positive probability of the strictly worse payoff \(W_i\) from the
own-turn state. If \(\Delta_i=0\), every strategy obtains the same
payoff. This proves the first three rows.

Now suppose \(s_j=0\). Under any deviation, the only possible outcomes are
player \(i\)'s sole survival, worth \(W_i\), and permanent coexistence,
worth \(C_i\). Hence the best possible utility is
\(\max\{W_i,C_i\}\). Every positive stationary shooting probability
guarantees the first outcome, while permanent passing guarantees the second.
The last three rows follow, and the same bound applies to every
history-dependent deviation. \(\square\)

The positive-rate interval \((0,1]\) in the fourth row is intentional.
Against a permanently passing opponent, firing ever more slowly does not
change the eventual outcome, but the limiting strategy of never firing does.
The best-response correspondence need not have a closed graph at the passing
profile.

## 4. All stationary equilibria

### Theorem 2

The following table is an exhaustive classification, including all ties and
all stationary mixtures. Whenever the stated conditions hold, every listed
strategy is a stationary Markov-perfect equilibrium.

| Family | Strategy | Necessary and sufficient conditions |
|---|---|---|
| Permanent coexistence | \((s_1,s_2)=(0,0)\) | \(C_1\geq W_1\) and \(C_2\geq W_2\) |
| Only 1 fires | \(s_1\in(0,1],\ s_2=0\) | \(W_1\geq C_1\) and \(L_2\geq W_2\) |
| Only 2 fires | \(s_1=0,\ s_2\in(0,1]\) | \(L_1\geq W_1\) and \(W_2\geq C_2\) |
| Both fire | \(s_1,s_2>0\) | \(W_i\geq L_i\) for both players; moreover \(s_i=1\) whenever \(W_i>L_i\) |

In the last family, a player with \(W_i=L_i\) can use any positive firing
probability. The table follows by intersecting the two best-response
correspondences in Theorem 1. Its four cases partition all stationary
profiles by which players fire with positive probability. In particular it
is sufficient against arbitrary unilateral deviations, not only stationary
ones. \(\square\)

The accuracies affect equilibrium values and expected duration, but not the
conditions in this classification, as long as both accuracies are positive.
Perfect accuracy is included. Requiring equilibrium from both turn states
matters: an initial-state-only Nash equilibrium can leave an action arbitrary
at a state made unreachable by a perfect first shooter.

## 5. Exact existence obstruction

### Theorem 3

A stationary Markov-perfect equilibrium fails to exist **if and only if**,
after possibly interchanging the players, their strict preference orders are

\[
\boxed{C_1>W_1>L_1,\qquad L_2>W_2>C_2.}
\tag{3}
\]

Every tie in the relevant comparison removes this obstruction.

### Proof

Under (3), permanent coexistence is blocked by player 2, who prefers to
shoot a permanently passing opponent. If both fire, player 2 prefers to pass
and be eliminated. If only player 1 fires, that player prefers to pass
forever. If only player 2 fires, player 1 prefers to defend by firing. Thus
every row of Theorem 2 is excluded.

Conversely, suppose no row applies. Excluding the last row means at least one
player has \(W_i<L_i\); relabel so that \(W_2<L_2\). Because the
"only 1 fires" row is unavailable, \(W_1<C_1\). The permanent-coexistence
row then forces \(W_2>C_2\). Finally, because the "only 2 fires" row is
unavailable, \(W_1>L_1\). These are exactly (3). \(\square\)

For a concrete example with all utilities in \([0,1]\), take any positive
accuracies and

\[
(W_1,L_1,C_1)=(1/2,0,1),\qquad
(W_2,L_2,C_2)=(1/2,1,0).
\tag{4}
\]

No stationary equilibrium exists. The obstruction concerns stationary
equilibrium profiles; no conclusion about unrestricted history-dependent
equilibria is needed here. If a larger elimination game contains this duel
as a physical subgame, it likewise has no stationary Markov-perfect
equilibrium, because that concept requires an equilibrium in every subgame.

At \(p_1=p_2=1\), (4) is a positive affine rescaling of the classical
alternating stopping-game example of Solan and Vieille (2003), reproduced as
Example 1 in Kuipers, Flesch, Schoenmakers, and Vrieze,
[*Subgame perfection in recursive perfect information games*](https://link.springer.com/article/10.1007/s00199-020-01260-6),
*Economic Theory* 71 (2021), 603--662. Their two stopping payoff vectors are
\((-1,2)\) and \((-2,1)\), with nontermination payoff \((0,0)\); apply
\(u'_1=(u_1+2)/2\) and \(u'_2=u_2/2\). The direct classification above
establishes the stationary obstruction for every pair of positive accuracies,
including unequal and imperfect accuracies.

## 6. Why one-step checks alone are insufficient

Fix an opponent who always passes, and suppose \(C_i>W_i\). If player
\(i\) uses any positive stationary shooting probability, eventual sole
survival occurs almost surely and its actual value is \(W_i\) in both
turn states. Passing once and then resuming that strategy gives \(W_i\);
shooting once and then resuming it also gives \(W_i\). Every local
one-step inequality for that player is therefore an equality.

Nevertheless passing **forever** yields \(C_i>W_i\). A verification
criterion must explicitly compare against the value of a closed coexistence
class, or otherwise control the limiting payoff on infinite play.

This can invalidate an entire candidate profile, not merely an individual
best-response argument. Set

\[
(W_1,L_1,C_1)=(1/2,0,1),\qquad
(W_2,L_2,C_2)=(0,1,0)
\]

and let player 1 shoot with positive probability while player 2 always
passes. Player 2 is already attaining its maximal payoff. Player 1's local
one-step tests all hold with equality, but permanent passing improves its
payoff from \(1/2\) to 1. Thus this profile is not an equilibrium.

## 7. Positive affine changes of utility

For each player separately, let

\[
u'_i(S)=a_i u_i(S)+b_i,\qquad a_i>0.
\]

Every expected utility changes by the same positive affine map, so all best
responses and equilibria are unchanged. The comparisons in Theorems 1--3
make this invariance explicit.

When \(W_i>L_i\), one can normalize those two duel outcomes to 1 and 0:

\[
u'_i(S)=\frac{u_i(S)-L_i}{W_i-L_i},\qquad
C'_i=\frac{C_i-L_i}{W_i-L_i}.
\]

The normalized coexistence payoff need not belong to \([0,1]\). If
\(W_i<L_i\), a positive affine map cannot send \(W_i\) to 1 and
\(L_i\) to 0; it would reverse a genuine preference. If \(W_i=L_i\),
those two outcomes cannot be separated by an affine normalization at all.

In a multiplayer game, assigning utility zero to every outcome in which a
player is absent is a substantive restriction unless all those outcomes were
already tied. A positive affine map preserves every equality and every strict
comparison, and cannot collapse different death outcomes to a common value.
One may normalize the minimum and maximum of a nonconstant finite utility
table to 0 and 1, but that does not prescribe which survivor sets attain
those extrema.

## 8. Player-specific normalized survival utilities

Suppose now that

\[
W_i=1,\qquad L_i=0,\qquad C_i=\lambda_i\in[0,1].
\]

The complete classification reduces to:

- Both players always shoot, for every pair \((\lambda_1,\lambda_2)\).
- Both players always pass, additionally, exactly when
  \(\lambda_1=\lambda_2=1\).
- There are no other stationary equilibria, including no nontrivial
  stationary mixed equilibria.

Thus full shooting is the unique duel continuation whenever at least one
player strictly prefers sole survival to the pair surviving. At the
survival-only endpoint for both players there are exactly two continuations,
full shooting and permanent coexistence. In larger games, this rule applies
separately to every pair, with \(\lambda_i=u_i(\{i,j\})\).

At the full-shooting equilibrium, player \(i\)'s own-turn utility is

\[
\frac{p_i}{p_i+p_j-p_i p_j},
\]

and its utility from the opponent's turn is

\[
\frac{(1-p_j)p_i}{p_i+p_j-p_i p_j}.
\]

The coexistence payoffs do not enter these expressions: the stationary
opponent's positive shooting rate forces eventual elimination even if the
player deviates.

More generally, if \(\lambda_i\) is permitted to lie outside
\([0,1]\), the same full-shooting equilibrium remains, and permanent
coexistence is additionally an equilibrium exactly when both
\(\lambda_i\geq1\). No exactly-one-active equilibrium is possible
because each player strictly prefers its own sole survival to the other's.

## 9. Zero-accuracy boundary

Positive accuracies were used only to equate positive firing probability with
a positive probability of eliminating the opponent. If both accuracies are
zero, every strategy profile is an equilibrium and the outcome is always
coexistence.

If only player \(i\)'s accuracy is zero, its strategy cannot affect any
outcome and is arbitrary. Player \(j\) faces an effectively nonshooting
opponent: it uses any positive firing probability when \(W_j>C_j\),
passes when \(W_j<C_j\), and may use any firing probability when they
are equal. This covers all stationary equilibria at that boundary. The main
multiplayer framework can retain positive accuracies while handling these
degenerate cases separately.
