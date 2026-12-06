# Exact mixed-stage classification with several perfect shooters

The [arbitrary-player framework](n-player.md) gives a complete stationary
equilibrium characterization and a whole-game polynomial certificate.
This note gives an additional constructive result: **with rational
accuracies and fixed rational continuation values, every stationary
equilibrium of an arbitrary finite survivor-set stage can be classified
by exact flow polyhedra.** Tied accuracies, tied targets, and any number of
perfect shooters are included.

The implementation is [n_player_mixed_stage.py](../n_player_mixed_stage.py).
It extends the earlier
[survivor_utility_mixed.py](../survivor_utility_mixed.py) solver, whose
single-cycle boundary construction supports at most one perfect shooter.
The extension preserves incentives at every starting state, including
states hidden behind an earlier certain hit.

This is a conditional stage theorem. Smaller-state continuation policies
are already fixed and must agree wherever different entry routes reach
the same smaller state. The result does not assert equilibrium existence,
does not choose a unique equilibrium, and does not turn arbitrary
algebraic lower-state values into rational coefficients.

General algebraic equilibrium certification and recurrent-class handling
are established stochastic-game methods; see
[Ummels and Wojtczak (2011), Theorem 8 and Remark 14](https://arxiv.org/pdf/1109.6220).
This note develops a representation adapted to cyclic elimination stages.
The [literature review](literature-review.md) distinguishes that specialized
representation from general semialgebraic existence results; it makes no
novelty claim for the flow construction.

## 1. Stage data and the response conditions

Let \(S\) contain \(m\) survivors in a fixed cyclic order. For each
shooter \(i\), assume \(0<p_i\le1\). Let \(d^{ij}\) be the full payoff
vector after the successful shot \(i\to j\), and let \(c=u(S)\) be the
payoff vector for permanent coexistence.

Put

\[
r_i=\max_{j\ne i}d_i^{ij},\qquad
T_i=\operatorname*{argmax}_{j\ne i}d_i^{ij}.
\]

Every equilibrium shot by \(i\) must target \(T_i\): all targets have the
same miss continuation and the same accuracy. Retaining every maximizing
target is essential because their continuation values for other players
may differ.

Write \(x_{ij}\) for the probability of shooting \(j\), and put

\[
s_i=\sum_{j\in T_i}x_{ij},\qquad q_i=1-p_i s_i,\qquad
Q=\prod_{i\in S}q_i.
\]

If \(V_i^{i^+}\) is \(i\)'s value when the next actor in the cycle moves,
the gain from firing at a maximizing target rather than passing is
\(p_i(r_i-V_i^{i^+})\). We use three response labels:

| Label | Firing constraint | Response constraint |
|---|---|---|
| P | \(s_i=0\) | \(V_i^{i^+}\ge r_i\) |
| F | \(s_i=1\) | \(V_i^{i^+}\le r_i\) |
| I | \(0\le s_i\le1\) | \(V_i^{i^+}=r_i\) |

The I label includes both endpoints. Different labeled cells can
therefore describe the same equilibrium.

There is one additional nontermination condition. If \(r_i<c_i\), player
\(i\) cannot be the only active player: passing forever would yield
\(c_i\) instead of \(r_i\). Thus every proper equilibrium satisfies

\[
\sum_{h\ne i}s_h>0\quad\hbox{whenever }r_i<c_i.
\tag{1}
\]

When another player fires positively, eventual departure from the stage
occurs almost surely under every deviation by \(i\). The ordinary
response conditions then suffice. When all other players pass, condition
(1) supplies the missing comparison with permanent passing. Consequently
the characterization permits arbitrary unilateral behavioral deviations,
including history-dependent ones, although the equilibrium profile itself
is stationary. The all-pass profile is handled separately and is an
equilibrium exactly when \(c_i\ge r_i\) for every \(i\).

## 2. The positive-cycle case

Choose any reference point in the cyclic order. For an actor \(i\), let
\(P_i\) be the probability of reaching \(i\)'s turn without a hit in this
reference cycle. Define first-cycle successful-hit masses

\[
z_{ij}=P_i p_i x_{ij},\qquad z_i=\sum_{j\in T_i}z_{ij}.
\]

If \(Q>0\), every prefix is positive, even when several accuracies equal
one. The transformation has the inverse

\[
P_i=1-\sum_{h\text{ before }i}z_h,\qquad
x_{ij}=\frac{z_{ij}}{p_iP_i}.
\tag{2}
\]

For fixed \(Q\), the probability constraints become affine:

\[
z_{ij}\ge0,\qquad
\sum_i z_i=1-Q,\qquad
z_i\le p_i\left(1-\sum_{h\text{ before }i}z_h\right).
\tag{3}
\]

P sets \(z_i=0\); F makes the capacity inequality an equality.
For a nonlast actor, define

\[
G_i=
\sum_{\substack{h\text{ after }i\\j\in T_h}}
 z_{hj}(d_i^{hj}-r_i)
+Q\sum_{\substack{h\text{ before }i\\j\in T_h}}
 z_{hj}(d_i^{hj}-r_i).
\tag{4}
\]

The own-hit terms vanish because all used targets maximize \(i\)'s own
successful-hit value. Direct cyclic evaluation gives

\[
V_i^{i^+}-r_i=\frac{G_i}{P_{i^+}(1-Q)}.
\tag{5}
\]

For the last actor, cancel the common positive factor \(Q\): its response
row is \(\sum_{h\ne i,j}z_{hj}(d_i^{hj}-r_i)\). Thus P requires a
nonnegative row, F a nonpositive row, and I a zero row. The coefficients
are affine functions of \(Q\), so each support pattern is a
one-parameter family of polyhedra.

Condition (1) becomes the strict affine guard

\[
\sum_{h\ne i}z_h>0.
\tag{6}
\]

The existing exact projection kernel decomposes the parameter range into
open intervals and point cells, retaining isolated values and rank-drop
fibers. The range is
\(\prod_i(1-p_i)\le Q<1\), with \(Q=0\) removed from this branch. A perfect
player cannot receive the F label here.

## 3. Why a single flow cycle is insufficient at \(Q=0\)

With several certain hits in one cyclic profile, a flow measured from one
starting state becomes zero after the first certain hit. Those zero
prefixes conceal the actions of later players. These actions still matter
for Markov perfection: another starting state can put any of those players
first.

Rotating the reference cycle solves the problem when at most one player
is both perfect and fully firing. With several such players, no rotation
makes all recovery prefixes positive. Separate flow blocks resolve this
boundary exactly.

Let

\[
H=\{i:p_i=1,\ s_i=1\}.
\]

Because accuracies are positive, \(Q=0\) holds exactly when
\(H\ne\varnothing\). Partition the cycle into blocks, each beginning
immediately after one member of \(H\) and ending at the next member of
\(H\). Each actor occurs in exactly one block.

For example, with order \(A,B,C,D,E\) and \(H=\{A,C\}\), the blocks are
\((B,C)\) and \((D,E,A)\).

## 4. Block capacities and exact recovery

Within each block, reset the initial prefix to one and use
\(z_{ij}=P_i p_i x_{ij}\). For a block \(B\),

\[
\sum_{i\in B}z_i=1,\qquad
P_i=1-\sum_{\substack{h\in B\\h\text{ before }i}}z_h,\qquad
0\le z_i\le p_iP_i.
\tag{7}
\]

The endpoint belongs to \(H\), fires fully, and absorbs the remaining
prefix. A perfect nonendpoint must satisfy

\[
P_i-z_i>0.
\tag{8}
\]

This strict guard makes \(H\) the exact set of full perfect shooters. It
also guarantees that every recovery denominator is positive. Inductively,
an imperfect actor leaves
\(P_{i^+}\ge(1-p_i)P_i>0\), and a perfect nonendpoint leaves a positive
prefix by (8). The endpoint's prefix is therefore positive too.

The inverse remains \(x_{ij}=z_{ij}/(p_iP_i)\), separately in each block.
Total mass over all blocks is \(|H|\), rather than one. The block
coordinates describe separate starting experiments; they are not a
single probability distribution.

## 5. Every off-path response remains linear

For a nonendpoint actor \(i\), use only the part of its block after \(i\):

\[
K_i=
\sum_{\substack{h\text{ after }i\text{ in its block}\\j\in T_h}}
z_{hj}(d_i^{hj}-r_i).
\tag{9}
\]

The next full perfect shooter guarantees a hit before returning to \(i\).
Consequently

\[
V_i^{i^+}-r_i=\frac{K_i}{P_{i^+}}.
\tag{10}
\]

For an endpoint \(h\in H\), let \(B^+(h)\) be the block beginning
immediately after \(h\), and define

\[
K_h=\sum_{\substack{i\in B^+(h)\\j\in T_i}}
z_{ij}(d_h^{ij}-r_h).
\tag{11}
\]

Here the following block starts with prefix one and ends with a certain
hit, so

\[
V_h^{h^+}-r_h=K_h.
\tag{12}
\]

Every endpoint thus has its own correct response row, independently of
which endpoint was reached first from another starting state.

If \(H\) has one member, its following block is the same block and
includes the endpoint again. Its own-hit terms vanish, so (11) reduces
to the earlier canceled-last-row condition. If an explicitly requested
I-labeled actor lies in \(H\), impose \(K_h=0\), preserving I's endpoint
semantics.

As before, P requires \(K_i\ge0\), F requires \(K_i\le0\), and I requires
\(K_i=0\). Condition (1) becomes
\(\sum_{h\ne i}z_h>0\), summed over all blocks. All block prefixes are
positive, so \(z_h>0\) is equivalent to \(s_h>0\). With at least two full
perfect shooters this particular guard is automatically satisfied, but
keeping it is harmless.

Equations (7), the response constraints, the support constraints, and the
strict guards are all affine with rational coefficients. For fixed
\(H\) and support labels, the \(Q=0\) equilibrium set is therefore the
rational image of a rational polytope intersected with strict affine
half-spaces.

## 6. Strict guards and vertices

The implementation stores every vertex of the **closed** polytope and
checks the strict guards on the selected convex combination. An
individual vertex may fail a guard while a combination of invalid
vertices is valid. Removing those vertices would lose equilibria.

All guards used here are nonnegative throughout the closed polytope:
(8) is a capacity slack, and the sole-active guards are sums of
nonnegative flows. A simultaneous strict solution exists if and only if
the barycenter of all closed vertices satisfies every guard. Indeed, if a
nonnegative affine guard is positive anywhere, it is positive at some
vertex, and hence positive at the barycenter. This proves the exactness
of the feasibility test and supplies a canonical admissible sample.

For a small example, take two perfect players, every singleton utility
zero, and coexistence utility one. Any profile in which both fire
positively is an equilibrium, as is universal passing. In the boundary
chart \(H=\{A\}\), B's firing probability must lie strictly between zero
and one. Both closed flow vertices are individually excluded from this
chart: one makes A the only active player; the other makes B fully
perfect as well and belongs to a different chart. Both remain stored,
since their interior convex combinations are exactly the valid equilibria
in this chart.

## 7. Enumeration and completeness

For the unrestricted union, label every full perfect shooter F, including
indifferent ones. Each of the \(3^m\) response patterns then has either:

- no perfect F actor, and the positive-\(Q\) construction applies; or
- at least one perfect F actor, and those actors form \(H\) for the
  zero-\(Q\) block construction.

Every proper equilibrium belongs to one of these patterns. Every
retained flow recovers a strategy with the stipulated support, all
response conditions, and all permanent-pass conditions. The separately
checked all-pass profile completes the classification.

If the caller restricts the allowed support labels, every subset of
perfect I actors is additionally considered for inclusion in \(H\).
This avoids changing the meaning of I at its fully firing endpoint.
Restricted-support calls can consequently require additional block
charts; the \(3^m\) bound refers to the default unrestricted construction.

Exact vertex enumeration can be expensive, especially with many tied
targets. The finite construction is a completeness result, not a
polynomial-time claim.

## 8. API and example

The input is a **survivor_utilities.Stage** with rational parameters.
The result has **positive_cells**, **zero_cells**, their concatenation
**cells**, an independently checked **all_pass** profile or **None**, and
the input stage's **lower_verified** flag.

~~~python
from fractions import Fraction
import survivor_utilities as games
import n_player_mixed_stage as mixed

game = games.build_game((1, 1), {
    "A": (0, 0),
    "B": (0, 0),
    "AB": (1, 1),
})
stage = games.build_stage(game, "AB", {})
solution = mixed.solve_stage(stage, statuses="II")

# One open positive-cycle interval, 0 < Q < 1.
positive = solution.positive_cells[0]
profile = positive.profile(Fraction(1, 2))
assert games.stage_is_equilibrium(stage, profile)

# Three zero-cycle charts: H={A}, H={B}, and H={A,B}.
assert {cell.full_perfect for cell in solution.zero_cells} == {
    (0,), (1,), (0, 1)
}
for cell in solution.zero_cells:
    profile = cell.profile()       # admissible closed-vertex barycenter
    assert games.stage_is_equilibrium(stage, profile)

assert games.stage_is_equilibrium(stage, solution.all_pass)
~~~

All exposed player and target indices are original game indices, including
when the stage contains a nonconsecutive survivor subset. Status positions
refer to the increasing order of those indices. **ZeroCycleCell.blocks**
and **full_perfect** expose the block partition and its endpoints.
**flow_vertices()** returns closed-polytope vertices. **profile()**
accepts exact convex weights and rejects combinations violating a strict
guard. Positive-cycle interval cells also require a parameter \(Q\) in
their open interval; point-cell recovery can omit it.

The lower continuation selection is accepted as supplied. The
**lower_verified** flag records whether the Stage builder checked it;
the stage solver does not independently reconstruct or validate missing
lower policies.

For algebraic lower continuation values, use
[n_player_mixed.py](../n_player_mixed.py): its stage and whole-game
polynomial systems and exact algebraic candidate checking avoid this
rational-projection restriction. That module is a compiler and verifier,
not a general-purpose quantifier-elimination solver. In particular, a
rational game can have algebraic mixed continuation values, so repeatedly
applying only the rational stage solver is not a complete automatic
whole-game mixed solver.

## 9. Validation

The [focused tests](../tests/test_n_player_mixed_stage.py) cover a
perfect-perfect duel from both starting states; positive-\(Q\) intervals
with several perfect accuracies; all I-labeled full endpoints; invalid
vertices with valid convex combinations; a five-player block partition
with partial perfect and imperfect shooters; a concealed off-path
profitable deviation; agreement with the previous solver on its supported
duel domain; arbitrary original indices and cycle order; and explicit
rejection of algebraic coefficients by the rational flow solver.

An independent audit also compared 21 pure-support feasibility results
with the complete-deviation stage verifier using signed continuation
vectors, unique maximizing targets, several cycle orders, and two or
three perfect shooters. Every comparison and returned sample agreed.
