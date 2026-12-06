# Player-specific and survivor-set-dependent utilities

This note develops the complete recursive stationary-equilibrium framework for
sequential elimination games with arbitrary finite survivor-set utilities.
It includes a closed-form duel classification, exact continuation conditions
for any number of players, a constructive mixed classification for fixed
lower continuations, utility regions supporting a fixed strategy, and
existence and nonexistence results.

The detailed applications in this note concern three and four players.
The [arbitrary-player extension](n-player.md) adds complete pure enumeration,
global best responses, a shared quadratic whole-game formula, and exact
five- and six-player examples. The general verification theorem permits
any positive accuracies, including ties and multiple perfect shooters.
The inherited four-player existence theorem uses the positive,
pairwise-distinct accuracy assumptions of the baseline research.

The [complete mixed-stage solver](n-player-mixed-stages.md) now handles
several perfect shooters by a zero-cycle block partition. The
[cyclic-utility nonexistence theorem](n-player-nonexistence.md) strengthens
the obstruction below: even own sole survival strictly best and all draws
worth zero do not ensure stationary equilibrium, starting with three players.

These are stationary equilibrium profiles; their verification allows
arbitrary unilateral behavioral deviations. History-dependent equilibrium
profiles remain a separate research problem.

**Literature context.** Survivor-set preferences, including preferences
after one's own death, are explicit in
[Kilgour and Brams (1997), Section 4](https://doi.org/10.1080/0025570X.1997.11996570)
and [Bossert, Brams, and Kilgour (2002)](https://depot.erudit.org/dspace/bitstream/000665dd/1/000048pp.pdf).
The reduction through smaller survivor sets to stopping games is already
described by [Solan and Vieille (2003)](https://www.math.tau.ac.il/~eilons/deterministic4.pdf).
The present framework supplies a precise formulation and specialized
classification; the [literature review](literature-review.md) records
the established foundations and unresolved priority comparisons.

## 1. Specify the payoff on every play

Let \(N=\{1,\ldots,n\}\). A fixed cyclic order skips eliminated players.
At a turn, the acting survivor either passes or targets another survivor.
A shot by \(i\) succeeds independently with probability \(p_i\in(0,1]\).
There is no discount, shot cost, finite ammunition, or automatic end after a
round of passes.

A play contains at most \(n-1\) eliminations. Consequently its survivor set
eventually stabilizes, on every play, at a nonempty set \(S_\infty\).
For each original player specify a finite real utility table

\[
u_i:2^N\setminus\{\varnothing\}\longrightarrow\mathbb R.
\]

The realized payoff and optimization criterion are

\[
U_i=u_i(S_\infty),\qquad \max \mathbb E[U_i].
\tag{1}
\]

Thus perpetual coexistence in \(S\) receives \(u_i(S)\), rather than an
unspecified or automatically zero payoff. If \(i\notin S\), the entry
\(u_i(S)\) describes that player's preferences about who survives after its
elimination. An eliminated player has no further actions, but this component
must still be propagated in continuation values.

Utilities do not depend on the time, number of shots, identity of the killer,
or order of eliminations. Adding any of those features requires a larger
outcome or state description.

All parameters are common knowledge. Stationary behavioral randomization
uses only the current survivor set and acting player, with fresh independent
random draws. A hidden persistent random seed or a public-history trigger
would introduce an additional state and is not included.

### A useful hierarchy

The following hierarchy separates progressively stronger preference models.

| Model | Utility specification | Free entries for 3 players | Free entries for 4 players |
|---|---|---:|---:|
| Sole survival | \(u_i(S)=\mathbf1_{\{S=\{i\}\}}\) | 0 | 0 |
| Common coexistence | Own sole survival 1, death 0, shared survival \(\lambda\) | 1 | 1 |
| Player-specific coexistence | Shared survival \(\lambda_i\) | 3 | 4 |
| Player-specific survivor count | Shared survival \(\lambda_{i,|S|}\) | 6 | 12 |
| Survivor identity, zero payoff after death | Own sole survival 1; free \(u_i(S)\) for \(i\in S,\ |S|\ge2\); zero if \(i\notin S\) | 9 | 28 |
| Fixed singleton preferences, arbitrary other entries | \(u_i(\{j\})=\mathbf1_{\{i=j\}}\) | 12 | 44 |
| Unrestricted survivor-set utility | Every \(u_i(S)\) is free | 21 | 60 |

The last row has \(n(2^n-1)\) raw entries. The zero-death row has
\(n(2^{n-1}-1)\). These counts precede any positive affine identification.

For the first substantive extension of the survival problem, it is useful
to retain

\[
u_i(\{i\})=1,\qquad u_i(S)=0\quad(i\notin S),\qquad
0\le u_i(S)\le1\quad(i\in S).
\tag{2}
\]

Within (2), survivor-identity dependence is fully flexible; there is no need
to tie different players' coexistence payoffs. Monotonicity under adding
opponents is a further optional restriction, not part of the definition.

Each player's entire utility table can be transformed by
\(u'_i=a_i u_i+b_i\), \(a_i>0\), without changing equilibrium. A different
affine transformation for each survivor set is not innocuous. Nor can one
normalize genuinely different death outcomes to the same value: that
changes preferences.

For an identity-dependent parametrization, let \(C\subseteq N\setminus\{i\}\)
be the other survivors. Every own-alive utility function has a unique
expansion

\[
u_i(\{i\}\cup C)=\sum_{D\subseteq C}\beta_{i,D},
\qquad
\beta_{i,D}=\sum_{E\subseteq D}(-1)^{|D|-|E|}
u_i(\{i\}\cup E).
\tag{3}
\]

Here \(\beta_{i,\varnothing}=1\) under (2). Keeping only singleton \(D\)
gives additive effects of individual co-survivors; larger \(D\) allow
interactions. Arbitrary coefficients need not satisfy the bounds or
monotonicity in (2), so those constraints must be imposed separately.

## 2. Equilibrium and actual outcome probabilities

A physical state is \((S,t)\), with \(t\in S\) the next shooter. A stationary
Markov-perfect equilibrium is a stationary profile that is a best response
after every such state, against arbitrary unilateral behavioral deviations.
This includes physical states that have zero probability under the proposed
profile.

For a fixed profile \(\sigma\), let

\[
\pi_\sigma^{S,t}(T)=
\Pr_\sigma(S_\infty=T\mid S,t).
\]

Then

\[
V_i^\sigma(S,t)=
\sum_{\varnothing\ne T\subseteq S}\pi_\sigma^{S,t}(T)u_i(T).
\tag{4}
\]

The distribution \(\pi_\sigma\) depends on accuracies and strategies, and is
independent of utilities. Thus evaluating a strategy and determining whether
its incentives are consistent with a utility table are separate operations.

Under a stationary profile, a nonsingleton survivor set either has an
active shooter and is left almost surely, or all its members pass and it is
a closed coexistence class. This gives an exact triangular evaluation by
increasing survivor-set size. Ordinary winning probabilities are recovered
only for the sole-survivor utility table.

## 3. The duel is completely resolved

For a pair \(\{i,j\}\), write

\[
W_i=u_i(\{i\}),\quad L_i=u_i(\{j\}),\quad C_i=u_i(\{i,j\}),
\]

and let \(s_i\) be player \(i\)'s firing probability. The complete
classification is:

| Active players | Necessary and sufficient conditions | All allowed firing probabilities |
|---|---|---|
| Neither | \(C_i\ge W_i\) for both players | \(s_1=s_2=0\) |
| Only 1 | \(W_1\ge C_1,\ L_2\ge W_2\) | \(s_1\in(0,1],\ s_2=0\) |
| Only 2 | \(L_1\ge W_1,\ W_2\ge C_2\) | \(s_1=0,\ s_2\in(0,1]\) |
| Both | \(W_i\ge L_i\) for both players | \(s_i=1\) if \(W_i>L_i\); any \(s_i\in(0,1]\) if \(W_i=L_i\) |

The conditions are independent of the positive accuracies. The accuracies
determine values and duration. If \(h_i=p_i s_i\) and
\(D=h_1+h_2-h_1h_2>0\), player \(i\)'s own-turn value is

\[
V_i^i=L_i+(W_i-L_i)\frac{h_i}{D}.
\tag{5}
\]

Against an active opponent, the sign of \(W_i-L_i\) determines whether
shooting or passing is better. Against a passing opponent, the correct
comparison is \(W_i\) versus \(C_i\): any positive stationary firing rate
eventually kills that opponent, while permanent passing preserves the pair.

The proof against arbitrary deviations, all ties, the exact existence
obstruction, and zero-accuracy duel boundaries are given in
[the arbitrary-utility duel note](general-utility-duels.md).

Under (2), every pair always has the mutual-shooting equilibrium. It also
has the mutual-passing equilibrium exactly when both members value the pair
at 1. There are no other stationary mixed duel equilibria. If the normalized
pair values are allowed outside \([0,1]\), mutual passing is additionally
possible exactly when both are at least 1.

## 4. Reduce a larger game to its selected smaller continuations

Fix a current survivor set \(S\), of size \(m\ge2\). Select stationary
equilibria for every proper survivor subset, consistently: a given subset
uses the same strategy whatever sequence of eliminations led to it.
Its value can nevertheless depend on the next shooter.

Write the current coexistence vector as \(c=u(S)\). For a successful shot
\(i\to j\), define the full original-player continuation vector

\[
d^{ij}
=
V^{S\setminus\{j\}}\!
\left(\operatorname{next}_{S\setminus\{j\}}(i)\right).
\tag{6}
\]

An eliminated player's coordinate is not automatically zero.

For each living player, define

\[
r_i=\max_{j\in S\setminus\{i\}}d_i^{ij},
\qquad
T_i=\operatorname*{arg\,max}_{j\in S\setminus\{i\}}d_i^{ij}.
\tag{7}
\]

These quantities measure the best continuation after a successful shot.
They depend on selected lower equilibria, and can be negative or larger
than one.

### Target lemma

Every shot used with positive probability in equilibrium targets a member
of \(T_i\). Indeed, replacing target \(j\) by \(k\) changes the one-action
value by

\[
p_i(d_i^{ik}-d_i^{ij}).
\]

The miss continuation is identical. This argument requires neither
nonnegative payoffs nor eventual singleton termination.

Let \(x_{ij}\) be the probability that \(i\) shoots \(j\), and put

\[
s_i=\sum_{j\ne i}x_{ij},\qquad
q_i=1-p_i s_i,\qquad
H_i=p_i\sum_{j\ne i}x_{ij}d^{ij},\qquad
Q=\prod_{i\in S}q_i.
\]

For a cycle \(i_1,\ldots,i_m\), if at least one player is active, then
\(Q<1\) and the actual value is

\[
V^{i_1}
=
\frac{\displaystyle\sum_{a=1}^m
\left(\prod_{b<a}q_{i_b}\right)H_{i_a}}
{1-Q}.
\tag{8}
\]

Rotating the cycle gives every starting-turn value. If all players pass,
the actual value is \(c\). One must assign this value from the payoff
definition; the singular Bellman equations do not determine it.

## 5. Complete equilibrium theorem for a fixed continuation selection

The following three cases exhaust every stationary mixed equilibrium.

### Case A: everybody passes

Universal passing at the current set, with the selected continuations
below it, is an equilibrium exactly when

\[
\boxed{c_i\ge r_i\quad\text{for every }i\in S.}
\tag{9}
\]

A lone deviator can preserve \(S\), or repeatedly shoot until its first
successful elimination. The latter can attain \(r_i\). Every more elaborate
deviation is bounded by \(\max(c_i,r_i)\), using optimality of the lower
continuations.

### Case B: exactly one player fires

Choose that player \(a\), a conditional target distribution
\(\mu\in\Delta(T_a)\), and any firing probability \(s_a\in(0,1]\).
All other players pass. Define

\[
w=\sum_{j\in T_a}\mu_j d^{aj}.
\]

This profile is an equilibrium exactly when

\[
\boxed{r_a\ge c_a,\qquad w_k\ge r_k
\quad\text{for every }k\in S\setminus\{a\}.}
\tag{10}
\]

The payoff vector is \(w\) from every starting turn, and \(w_a=r_a\).
The first inequality prevents the active player from switching to permanent
passing. The remaining inequalities prevent passive players from intervening.

The conditional target distributions form an explicit polytope. Every
positive firing rate gives the same eventual outcome distribution; the
rate changes only timing. A case with \(r_a=c_a\) includes both active and
peaceful possibilities only if the other players' conditions also hold.

### Case C: at least two players fire

Using the actual values (8), the necessary and sufficient conditions are

\[
\boxed{
\begin{aligned}
V_i^i&\ge V_i^{i^+},\\
V_i^i&\ge p_i d_i^{ij}+(1-p_i)V_i^{i^+}
&&\text{for every }j\ne i.
\end{aligned}}
\tag{11}
\]

Here \(i^+\) is the next current survivor. Every action in the support
attains equality automatically, since their weighted mean is \(V_i^i\).

The vector \(c=u(S)\) does not appear in this case. Even if one player
deviates, another active shooter remains and forces the current survivor set
to be left almost surely.

### Proof of sufficiency, including arbitrary deviations

Induct on survivor-set size. For a deviation by \(i\), if any other player
has a positive firing rate, each complete cycle without a hit survives a
fixed positive hazard from that unchanged opponent. First exit from \(S\)
therefore has a geometric tail under every deviation. The bounded candidate
continuation-value process is a supermartingale under (11). Stop at first
exit and use bounded convergence; optimality of the selected lower
equilibria then bounds every further deviating payoff.

If no opponent is active, a deviation either leaves \(S\) through one of
\(i\)'s successful shots or stays in \(S\) forever. Its payoff is bounded
by a convex combination of \(r_i\) and \(c_i\). Conditions (9) or (10)
attain their maximum. Negative utilities cause no problem because the
table is finite and hence bounded. This proves sufficiency in every case.
Necessity follows from the displayed shot, pass, and permanent-pass
deviations. \(\square\)

### Why checking only one action can fail

If everybody except \(a\) passes and \(a\) fires with positive probability,
its actual value is \(r_a\). Passing once and resuming its old strategy
still gives \(r_a\), so all its one-step checks can be equalities.
If \(c_a>r_a\), passing forever improves its payoff.

This is exactly the additional inequality in (10). Merely choosing a
solution of Bellman equations, or shifting all utilities to be nonnegative,
does not repair an incorrect infinite-play argument.

## 6. A polynomial classification that includes perfect shooters

For player \(i\), list the other players in cyclic order after \(i\), before
its next turn. Define

\[
Q_i=\prod_{h\ne i}q_h,\qquad
E_i=\sum_{h\ne i}
\left(\prod_{\substack{k\text{ strictly}\\\text{between }i,h}}q_k\right)
p_h\sum_jx_{hj}d_i^{hj},
\]

and

\[
R_i=r_i(1-Q_i)-E_i.
\tag{12}
\]

On a nonpassing profile supported on \(T_i\),

\[
r_i-V_i^{i^+}=\frac{R_i}{1-Q}.
\]

Consequently all ordinary response conditions are exactly

\[
\boxed{s_iR_i\ge0,\qquad (1-s_i)R_i\le0.}
\tag{13}
\]

A passer needs \(R_i\le0\); a full shooter needs \(R_i\ge0\); a player
mixing between pass and shoot needs \(R_i=0\). Target mixtures can occur
only inside \(T_i\).

Together with (9) and the single-active correction (10), this is a
complete algebraic classification for any fixed lower continuation
selection. It remains valid when several players are perfect and when
\(Q=0\), because no cyclic-prefix probability has been divided out.

### Exact global construction

Introduce strategy probabilities for every nonsingleton subset, and actual
value vectors for every next-shooter state. For each subset disjoin its
possible active sets. Always impose nonnegative target probabilities with
row sums at most one; impose a positive row sum exactly for each member of
the declared active set, and zero for its other members:

- If none is active, set its value vector equal to \(u(S)\) and impose
  \(u_i(S)\ge d_i^{ij}\) for every living player \(i\) and target \(j\).
- Otherwise impose the cyclic equations
  \(V^i=H_i+q_iV^{i^+}\), which determine the actual values because \(Q<1\),
  and all inequalities (11).
- If its active set is \(\{i\}\), impose \(V_i^i\ge u_i(S)\) as well.

Singleton values are the given utility vectors. The same lower-state value
variables are shared by every parent state, enforcing consistency.

These are finitely many polynomial equalities and inequalities. There are

\[
n(2^{n-1}-1)
\]

nonterminal physical states and

\[
n(n-1)2^{n-2}
\]

target-probability variables: respectively 28 and 48 for four players.

For rational or algebraic data, real quantifier elimination gives a finite
exact decision and classification procedure, including empty equilibrium
sets, isolated algebraic equilibria, ties, and continua. This is a
mathematical resolution by an explicit finite system; the repository does
not claim an implemented practical elimination of every utility parameter
and every lower-continuation selector simultaneously.

## 7. Extend the flow-polyhedron construction

For fixed rational lower continuations, a more useful computation is
available when at most one accuracy is perfect. Rotate that player last,
if one exists, and index the cycle \(1,\ldots,m\). Define

\[
P_i=\prod_{h<i}q_h,\qquad
z_{ij}=P_i p_i x_{ij},\qquad z_i=\sum_jz_{ij}.
\]

The variable \(z_{ij}\) is the unconditional first-hit mass for \(i\to j\)
in a reference cycle. Then

\[
P_i=1-\sum_{h<i}z_h,\qquad
\sum_i z_i=1-Q,\qquad
z_{ij}\ge0,\qquad z_i\le p_iP_i.
\tag{14}
\]

Use only targets in \(T_i\). The inverse is

\[
x_{ij}=\frac{z_{ij}}{p_iP_i},\qquad
\Pr_i(\text{pass})=1-\frac{z_i}{p_iP_i}.
\tag{15}
\]

All denominators are positive, including at \(Q=0\), because the only
possible perfect shooter was put last.

For \(i<m\), put

\[
K_i=
\sum_{h>i,j}z_{hj}(d_i^{hj}-r_i)
+Q\sum_{h<i,j}z_{hj}(d_i^{hj}-r_i),
\]

while for the last player put

\[
K_m=\sum_{h<m,j}z_{hj}(d_m^{hj}-r_m).
\tag{16}
\]

The last expression has its common \(Q\) factor canceled. Retaining that
factor would lose an incentive condition at \(Q=0\).

For each player choose a label from the following table.

| Label | Firing condition | Response condition |
|---|---|---|
| P | \(z_i=0\) | \(K_i\ge0\) |
| F | \(z_i=p_iP_i\) | \(K_i\le0\) |
| I | \(0\le z_i\le p_iP_i\) | \(K_i=0\) |

The I label includes its endpoints, so different systems can overlap.
For fixed \(Q\in[\prod_i(1-p_i),1)\), every condition is linear in the
flow variables. There are \(3^m\) systems: 27 for a truel and 81 for four
players.

For arbitrary utilities these systems describe all proper Bellman
candidates. The exact correction is especially simple: whenever
\(r_i<c_i\), also require

\[
\boxed{\sum_{h\ne i}z_h>0.}
\tag{17}
\]

This removes precisely the invalid face on which only \(i\) fires.
Add all-pass separately if (9) holds. Equations (14)--(17) and this
all-pass case give every stationary equilibrium for the fixed lower
selection.

### Computational treatment of open faces

An excluded vertex must not simply be deleted: its convex combinations
with another vertex may satisfy (17). Retain the vertices of the closed
polytope and enforce each strict guard on the chosen convex combination.

The average of all vertices satisfies every feasible guard (17), because
each guard is a sum of nonnegative coordinates. Thus the whole cell can be
discarded exactly when that average fails a guard. At an isolated \(Q\)
this is checked directly. On an open interval the zero pattern of each
vertex coordinate is constant between the exact projection's critical
roots, so a rational sample suffices.

The optional solver projects \(Q\) exactly, with rational functions on
open intervals and exact algebraic values at isolated fibers. It retains
the strict guards. This is a full fixed-continuation mixed solution,
not merely a search over a finite grid of strategies.

Several perfect shooters require a zero-prefix partition: a single
first-cycle flow can hide actions after a certain first hit. This
partition is now implemented in
[n_player_mixed_stage.py](../n_player_mixed_stage.py), with the complete
[block-flow proof](n-player-mixed-stages.md). Independent blocks ending at
full perfect shooters preserve all off-path incentives. The polynomial
system of Section 6 remains an alternative without prefix division.

## 8. Linear utility regions for any fixed strategy

There is a second, complementary exact description. Fix accuracies and a
complete stationary profile \(\sigma\), including its mixtures. For each
living player \(i\), survivor set \(S\), and action
\(a\in\{\text{pass}\}\cup(S\setminus\{i\})\), let \(\sigma^{i,S,a}\)
replace that player's strategy by the pure action \(a\) on every visit
to \(S\), and leave every other row unchanged.

Define an outcome-distribution difference from the player's own turn:

\[
b_{i,S,a}(T)=
\pi_\sigma^{S,i}(T)-\pi_{\sigma^{i,S,a}}^{S,i}(T).
\]

### Utility-region theorem

The fixed profile \(\sigma\) is a stationary Markov-perfect equilibrium
exactly for utility tables satisfying

\[
\boxed{\sum_{\varnothing\ne T\subseteq S}
b_{i,S,a}(T)u_i(T)\ge0
\quad\text{for every }i,S,a.}
\tag{18}
\]

This is a closed convex polyhedral cone in the raw utility coordinates.
Each constraint concerns only one player's utilities. With normalizations
or utility bounds imposed, intersect the cone with the corresponding
affine subspace or box.

### Proof

Against fixed stationary opponents, a player has an optimal pure stationary
best response at each stage. If an opponent is active, the first exit is
forced with a geometric tail. Its own-row value is a positive-denominator
linear-fractional function of its action probabilities, with a maximizing
pure action; the associated scalar Bellman optimum also bounds
history-dependent strategies. If no opponent is active, permanent passing
or repeatedly shooting a best target attains \(\max(c_i,r_i)\).
Induction over smaller survivor sets therefore proves that the complete
pure current-stage comparisons are sufficient.

It suffices to test from the deviator's own turn. Before the first visit
to that turn, the two compared profiles coincide, so a different starting
turn only multiplies the possible improvement by the probability of
reaching it before exit. Necessity is immediate. Substitution of (4)
gives (18). \(\square\)

There are at most

\[
\sum_{m=2}^n\binom nm m^2
=n(n+1)2^{n-2}-n
\]

such inequalities: 21 for three players and 76 for four. Some are zero or
redundant. This small certificate does not enumerate every global pure
deviation policy.

Every row \(b\) sums to zero, so translation of a player's utility leaves
it unchanged; positive scaling preserves its sign. With rational
accuracies and rational fixed strategies, all coefficients are rational.
This gives exact sensitivity analysis: one can identify precisely which
changes of preferences preserve a proposed equilibrium.

## 9. What player-specific coexistence changes in a truel

Suppose singleton utilities are baseline and every selected duel is the
mutual-shooting equilibrium. Let

\[
\theta_i=
\max_{k\ne i}
\frac{p_i(1-p_k)}{p_i+p_k-p_ip_k}.
\tag{19}
\]

Player \(i\) attains the maximum by killing its more accurate opponent and
facing the less accurate one. The remaining opponent shoots first in the
duel. For positive distinct accuracies, these are exactly the \(r_i\) in
(7).

For arbitrary full-triple coexistence utilities, including player-specific
ones, the complete truel classification conditional on those fighting
duels is:

1. Every baseline proper truel equilibrium remains.
2. All three passing is additionally an equilibrium exactly when
   \(u_i(ABC)\ge\theta_i\) for all three players.
3. There are no other stationary equilibria.

The baseline proper classification rules out a single-active equilibrium
independently of the current coexistence payoffs; all remaining proper
incentives coincide with the baseline.

Under (2), if every pair has at least one member who values that pair
strictly below 1, the fighting duel is its unique equilibrium. In that
case the preceding list is the complete game-wide classification.
The six pair utility entries have no further effect until a peaceful pair
becomes an admissible continuation.

For \(p=(1/4,1/2,3/4)\),

\[
(\theta_A,\theta_B,\theta_C)=(1/5,3/5,9/13).
\]

Thus \(u(ABC)=(1/4,2/3,3/4)\) supports all-three passing with fighting
duels. Each player's threshold is its own comparison; there is no reason
to replace the vector by a common parameter.

### An identity-dependent peaceful-pair example

Keep those accuracies and the cycle \(A,B,C\). Use death payoff zero and
own sole-survival payoff one. Set

\[
u_A(AC)=u_C(AC)=1
\]

and set every other shared-survival utility to zero. Select mutual passing
in \(AC\), and mutual shooting in \(AB\) and \(BC\). The unique stationary
current-triple equilibrium, including all possible mixtures, is

\[
A\to B,\qquad B\to C,\qquad C\to B.
\]

From \(A\)'s turn, its eventual survivor-set distribution is

\[
\Pr(AC)=\frac{17}{29},\qquad
\Pr(A)=\frac{24}{145},\qquad
\Pr(B)=\frac{36}{145}.
\tag{20}
\]

The corresponding utility vector is

\[
\left(\frac{109}{145},\frac{36}{145},\frac{17}{29}\right).
\]

The weakest player now shoots to reach the preferred peaceful pair.
Utilities need not sum to one: the \(AC\) outcome benefits both of its
members. Projecting all 27 support systems gives one cell, with all three
players firing, \(Q=3/32\), and a single flow vertex. This is an exact
uniqueness certificate for the specified lower selection.

A direct proof gives the same result. The successful-hit maxima are
\((r_A,r_B,r_C)=(1,3/5,1)\), with unique targets \((B,C,B)\).
Player \(B\) cannot pass: any active \(A\) or \(C\) would eventually kill
\(B\), while \(B\) could obtain a positive payoff by shooting \(C\);
all-pass also fails. With \(B\) active, waiting exposes \(A\) to a positive
chance that \(B\) kills \(C\), leaving \(A\) an own-turn duel value \(2/5<1\).
Thus \(A\) strictly fires fully. From \(C\)'s next state, \(A\) misses with
probability \(3/4\), after which active \(B\) can kill \(C\). Hence \(C\)
also strictly fires fully. The opponents' hits give \(B\) payoff zero,
whereas its best own hit gives \(3/5\), forcing \(B\) to fire fully as well.

## 10. Existence: what survives and what fails

### Robust termination

Call a profile robustly terminating if every unilateral deviation, after
every physical state, still reaches a singleton almost surely. A sufficient
condition is at least two active shooters in every nonsingleton survivor
set. There is then always an unchanged active opponent, and the finite
number of possible eliminations gives eventual singleton termination.

**Invariance theorem.** If two utility tables agree on singleton outcomes,
a robustly terminating stationary equilibrium for one is also an equilibrium
for the other. Both prescribed play and every unilateral deviation produce
the same realized payoff almost surely in the two games.

This also allows a positive affine change of each player's singleton
column. Consequently the baseline equilibria persist whenever

\[
u_i(\{i\})=W_i,\qquad
u_i(\{j\})=L_i\quad(j\ne i),\qquad W_i>L_i,
\tag{21}
\]

with completely arbitrary finite values on all nonsingleton sets.

### Existence through four players

For positive pairwise-distinct accuracies and up to four players, a
stationary equilibrium exists for every utility table satisfying (21).

Duels have two active shooters, and the baseline truels have their two
stronger players active. In the baseline four-player game, the earlier
existence proof gives

\[
\sum_i r_i>1
\]

for every selected baseline lower-truel equilibrium. All-pass is impossible.
A sole-active equilibrium would have a turn-independent winning-probability
vector \(v\) satisfying \(v_i=r_i\) for the active player and
\(v_k\ge r_k\) for every passer. That would imply
\(1=\sum_kv_k\ge\sum_kr_k>1\), a contradiction.
Hence every baseline four-player equilibrium has at least two active
shooters, and is robustly terminating.

The preceding invariance theorem now applies. In particular, stationary
existence holds throughout (2), including arbitrary player-specific and
survivor-identity-dependent coexistence values. It even holds when the
nonsingleton utilities are negative, exceed one, or include preferences of
eliminated players.

This is an existence result for complete profiles. It does not say that
every selected peaceful lower continuation admits an equilibrium extension,
nor that the persistent fighting equilibrium is unique or Pareto-efficient.

If all selected proper-subset continuations are baseline equilibria, the
complete four-player full-state set is the previous proper equilibrium
family, plus all-pass precisely when \(u_i(N)\ge r_i\) for every player.
No new sole-active family is possible for that selection, by the same
strict sum bound. Selecting peaceful lower continuations can change the
exit vectors and introduces the other cases of Sections 5--7.

### Unrestricted singleton preferences can prevent equilibrium

With two players, take any positive accuracies and utility vectors

\[
u(\{A\})=(1/2,1),\qquad
u(\{B\})=(0,1/2),\qquad
u(AB)=(1,0).
\tag{22}
\]

There is no stationary Markov-perfect equilibrium, even allowing mixtures.

- Both passing is blocked by \(B\), who prefers its own sole survival.
- Only \(A\) firing is blocked by \(A\), who prefers coexistence.
- Only \(B\) firing is blocked by \(A\), who prefers defending itself.
- Both firing is blocked by \(B\), who prefers being eliminated and leaving
  \(A\) alone.

The full duel theorem shows that nonexistence occurs exactly, up to
relabeling, when

\[
C_1>W_1>L_1,\qquad L_2>W_2>C_2.
\]

All entries in (22) are in \([0,1]\), so bounded or nonnegative utility
alone does not guarantee existence. A larger game containing such a duel
has no stationary Markov-perfect equilibrium, since every physical
subgame must have one.

At perfect accuracies this is an affine rescaling of the established cyclic
stopping-game obstruction discussed in the duel note. No novelty claim
is made for that obstruction.

### Strict preference for own sole survival is still insufficient

The [arbitrary-player extension](n-player-nonexistence.md) supplies a
stronger obstruction starting with three players. Take order ABC,
accuracies \((3/4,4/5,9/10)\), singleton vectors
\(u(A)=(1,1/4,0)\), \(u(B)=(0,1,1/4)\), and
\(u(C)=(1/4,0,1)\), and zero for every nonsingleton outcome. Every
player strictly prefers its own sole survival, every utility is in
\([0,1]\), and every draw is worth zero. All duels uniquely prescribe
mutual shooting, but the truel has no stationary mixed MPE.

The proof checks all activity patterns and gives an exact multiplicative
contradiction when all three fire. It embeds into every larger player
count. The same note classifies a symmetric cyclic-preference family
completely and proves a weighted-separation condition sufficient for
stationary stage existence at any player count. Neither result settles
universal arbitrary-player existence for the sole-survivor baseline.

## 11. Universal peace, credibility, and Pareto optimality

Passing at the current set with fighting lower continuations is different
from passing in every survivor set. The latter is a stationary equilibrium
exactly when

\[
\boxed{u_i(S)\ge u_i(S\setminus\{j\})
\quad\text{for every }i,j\in S,\ i\ne j.}
\tag{23}
\]

Necessity follows from repeatedly shooting one opponent and then passing.
For sufficiency, a lone deviator facing universal passers can only delete
opponents. Repeated application of (23) makes every eventual reachable
survivor set weakly worse for that deviator.

Under the bounded normalization (2), (23) holds exactly when

\[
u_i(S)=1\quad\text{whenever }i\in S.
\]

Thus universal passing throughout the whole game requires survival-only
utility within that normalized class. Less generous coexistence values can
still support peace at a particular larger set through credible fighting
continuations below it, as (9) shows.

Pareto optimality is a separate selection criterion. If the current
coexistence vector weakly dominates every reachable survivor-set utility
vector, it dominates every lottery over them. In particular, all players
receiving their maximal utility is Pareto optimal. The existence of a
fighting equilibrium or a coexistence equilibrium by itself makes no Pareto
claim.

For an initial-state Pareto comparison, specify whether alternatives are all
feasible outcome lotteries, all strategy profiles, or only equilibria.
Requiring Pareto efficiency in every survivor subgame is a stronger
selection rule than comparing only initial payoffs. No equilibrium-selection
criterion is built into the framework by default.

## 12. Exact software and scope

[The standard-library core](../survivor_utilities.py) accepts a complete
utility table, evaluates the eventual survivor-set distribution and all
expected utilities, checks complete stationary profiles, and enumerates
every pure equilibrium for a fixed current-stage continuation selection.

Its equilibrium certificate compares every complete pure current-stage
deviation, including permanent passing. It therefore implements the
infinite-play correction directly. Lower continuations are checked by
default when constructing a stage.

[The optional mixed solver](../survivor_utility_mixed.py) extends the
one-parameter flow projection to arbitrary signed utilities, with explicit
strict guards for excluded single-active faces. It solves a stage for
fixed rational lower continuations and at most one perfect shooter.

[The complete mixed-stage solver](../n_player_mixed_stage.py) extends that
interface to any number of perfect shooters. Positive-cycle cells retain
the one-parameter description; zero-cycle cells use independent flow
blocks to preserve every off-path response. The
[arbitrary-player pure solver](../n_player.py) enumerates complete shared
lower-policy selections and computes global unilateral best responses.

[The utility-region module](../survivor_utility_regions.py) supplies the
exact rational inequalities (18) for a fixed complete profile. These can
be intersected with normalization, monotonicity, or parameter-family
constraints.

The computations include exact checks of the arbitrary duel obstruction,
a one-step false positive rejected by permanent-pass verification,
dead-player externalities, the peaceful-pair example, baseline persistence
under extreme nonsingleton utilities, and an independent absorbing-chain
and complete-deviation comparison.

The mathematical framework covers all stationary mixed equilibria.
The implementation does not simultaneously eliminate every lower mixed
selector and every utility parameter. A user must supply consistent lower
continuations for stage-level mixed computation. Repeating the finite
recursive construction over all choices gives the full theoretical
correspondence.

The standard-library core and utility-region module use rational strategy
probabilities. The optional mixed solvers can also return exact irrational
algebraic probabilities, certified by symbolic projection. The
[algebraic compiler and evaluator](../n_player_mixed.py) now evaluates and
checks these without rounding, including preferences of eliminated
players. It also compiles the entire shared quadratic system, with optional
symbolic utility entries. General simultaneous quantifier elimination is
not implemented; this is distinct from the now-resolved arithmetic and
multiple-perfect-shooter boundaries.

## 13. Relation to existing literature

Kilgour's
[*Equilibrium points of Infinite Sequential Truels*](https://link.springer.com/article/10.1007/BF01774660)
(1977) studies truels with preassigned duel values and reports that stationary
equilibrium need not exist for some such values. Only the publicly available
abstract was consulted here. Our continuation values are generated by
explicit survivor-set utilities and consistent smaller-state equilibria.

Kehagias and Mastrakoulis,
[*Stationary and Nonstationary Equilibria of Duel and Truel with Random Shooting Order*](https://link.springer.com/article/10.1007/s10957-025-02873-4)
(2026, published online in 2025), study positive, zero, and negative
survivor-dependent rewards with random shooting order. That is a different
turn rule from the fixed cyclic model here; its abstract supplies relevant
context rather than a substitute for these proofs.

The nonexistence example at perfect accuracies is a positive affine
rescaling of the Solan--Vieille stopping game reproduced in Example 1 of
Kuipers, Flesch, Schoenmakers, and Vrieze,
[*Subgame perfection in recursive perfect information games*](https://link.springer.com/article/10.1007/s00199-020-01260-6)
(2021). That literature also explains why undiscounted infinite-play
verification and exact equilibrium existence require care.

No priority or peer-review claim is made for the results in this note.

