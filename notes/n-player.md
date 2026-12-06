# Arbitrary-player cyclic elimination games

The survivor-set framework extends to every finite number of players. This
note gives the recursive equilibrium theorem, complete finite algorithms,
an exact whole-game polynomial certificate, and precise existence results.
The strategy class remains stationary: a player's action depends only on
the surviving set and whose turn it is. Equilibrium verification allows
arbitrary unilateral behavioral deviations.

The main distinction is between **characterization** and **existence**.
All stationary equilibria admit a finite exact description for every
finite game. They need not exist for arbitrary utilities, even when each
player strictly prefers its own sole survival and every draw is worth
zero. The [nonexistence note](n-player-nonexistence.md) proves that stronger
obstruction, including a complete one-parameter truel classification.

For the sole-survivor baseline, the established distinct-positive-accuracy
existence theorem extends through four players. This note supplies exact
complete five- and six-player examples and arbitrary-player algorithms;
it does not claim a universal baseline existence theorem for larger games.

The [literature review](literature-review.md) identifies established
predecessors for the recursive reduction, mandatory-shooting existence,
stationary nonexistence, and algebraic verification. The unresolved
baseline question here is not asserted to be open throughout the literature.

## 1. The model and the outcome of every play

Let the original player set be \(N=\{1,\ldots,n\}\), with a fixed cyclic
order. Player \(i\) has accuracy \(0<p_i\le1\). Ties and several perfect
shooters are allowed. A physical state is \((S,i)\), where
\(\varnothing\ne S\subseteq N\) and \(i\in S\) is the next shooter.
With at least two survivors, the actor may pass or shoot any other
survivor. A hit removes the target, and the turn passes to the next
surviving player in the fixed order. Shots are independent. Singleton
states are terminal.

There are at most \(n-1\) eliminations. Consequently, on every infinite
play the survivor set eventually stops changing. Denote the eventual
nonempty set by \(S_\infty\), and specify a finite real payoff

\[
u_i(T),\qquad i\in N,\quad \varnothing\ne T\subseteq N.
\]

Player \(i\) maximizes \(\mathbb E[u_i(S_\infty)]\). Values for sets not
containing \(i\) describe preferences after elimination. Nonsingleton
values assign payoffs to infinite coexistence. There is no discount,
shot cost, time limit, or rule terminating the game after a round of
passing.

A stationary behavioral profile specifies probabilities
\(x^S_{ij}\ge0\) for shooting \(j\ne i\), with
\(s_i^S=\sum_{j\ne i}x^S_{ij}\le1\). Passing has probability
\(1-s_i^S\). We seek stationary Markov-perfect equilibria: complete
profiles that are equilibria from **every** physical state. An
unreachable smaller state still requires a credible prescription.

The baseline is

\[
u_i(T)=\mathbf1_{\{T=\{i\}\}}.
\]

The general engine excludes zero accuracies. Their duel boundary is
classified in the [arbitrary-utility duel note](general-utility-duels.md),
but zero accuracies would require additional multiplayer closed-class
cases below.

### Relation to mean-payoff games

Assign stage reward \(r_i(S,\text{actor})=u_i(S)\), extending singleton states
by self-loops. Since \(S_t\) stabilizes on every play,

\[
\lim_{T\to\infty}\frac1T\sum_{t=0}^{T-1}r_i(S_t,\text{actor}_t)
=u_i(S_\infty).
\]

This identification holds under arbitrary deviations. Thus the model is a
finite mean-payoff stochastic game. Theorem 8 and Remark 14 of
[Ummels and Wojtczak (2011)](https://arxiv.org/pdf/1109.6220) supply general
existential-real equilibrium machinery; imposing the no-improvement
conditions at every state gives the stationary MPE application.
The specialized recursions below exploit monotone elimination.

## 2. Solve one survivor set from its smaller continuations

Fix a set \(S\), \(|S|=m\ge2\), and a **consistent complete equilibrium
selection** on its proper survivor subsets. Let \(V^{T,t}\in\mathbb R^n\)
be the resulting vector of values at state \((T,t)\). Every vector retains
the coordinates of eliminated players.

Write \(i^+\) for the next actor in \(S\), and define

\[
d^{ij}=V^{S\setminus\{j\},\operatorname{next}_{S\setminus\{j\}}(i)},
\qquad c=u(S).
\tag{1}
\]

Thus \(d^{ij}\) is the continuation vector following a successful shot
\(i\to j\). Put

\[
r_i=\max_{j\in S\setminus\{i\}}d_i^{ij},\qquad
T_i=\operatorname*{argmax}_{j\in S\setminus\{i\}}d_i^{ij}.
\tag{2}
\]

### Target lemma

Every equilibrium shot by \(i\) targets a member of \(T_i\). Replacing
one target by another leaves the miss continuation unchanged, so the
gain is exactly \(p_i\) times the difference of their successful-hit
values. This does not generally select the most accurate opponent.
The values in (1) already incorporate the subsequent multiplayer game.

Tied targets must all be retained: they give the shooter the same value
but can give other players different values and hence different incentives.

### Evaluate a stationary stage profile

Suppress the superscript \(S\), and set

\[
q_i=1-p_i s_i,\qquad
H_i=p_i\sum_{j\ne i}x_{ij}d^{ij},\qquad Q=\prod_{i\in S}q_i.
\]

The actual vector values satisfy

\[
V^i=H_i+q_iV^{i^+}.
\tag{3}
\]

If someone fires with positive probability, \(Q<1\). For a rotation
\((i_1,\ldots,i_m)\) of the cycle, the unique solution is

\[
V^{i_1}=
\frac{\displaystyle\sum_{a=1}^m
\left(\prod_{b<a}q_{i_b}\right)H_{i_a}}{1-Q}.
\tag{4}
\]

If everyone passes, the actual value is \(V^i=c\) for every starting
actor. It is not an arbitrary solution of the homogeneous equations (3).
This special branch is essential in an undiscounted game.

## 3. Complete local equilibrium theorem

Conditional on the selected smaller equilibria, the following cases are
necessary and sufficient.

### A. Everybody passes

\[
\boxed{c_i\ge r_i\quad\text{for every }i\in S.}
\tag{5}
\]

Against permanent passers, player \(i\) can keep shooting at a best
target until the shot succeeds, obtaining \(r_i\), or pass permanently,
obtaining \(c_i\). Randomization and delay cannot improve on their maximum.

### B. Exactly one player \(a\) is active

Let \(\mu\in\Delta(T_a)\) be its conditional target distribution and
\(w=\sum_j\mu_jd^{aj}\). The firing probability may be any number in
\((0,1]\). The complete conditions are

\[
\boxed{r_a\ge c_a,\qquad w_k\ge r_k\quad(k\in S\setminus\{a\}).}
\tag{6}
\]

The active player eventually hits, so every starting actor has value
\(w\), and \(w_a=r_a\). Its additional alternative of **never** shooting
gives \(c_a\); that deviation is invisible to a naïve one-step check.
For every other player, the unchanged active opponent forces an exit.

### C. At least two players are active

Use the actual values (4). At every actor's own coordinate impose

\[
V_i^i\ge V_i^{i^+},\qquad
V_i^i\ge p_i d_i^{ij}+(1-p_i)V_i^{i^+}
\quad(j\ne i).
\tag{7}
\]

The evaluation equation makes the chosen row a weighted average of the
right-hand sides, so these inequalities also imply equality for every
used action. They are sufficient in this case: after any unilateral
deviation, at least one unchanged active opponent remains. As long as
the survivor set does not change, that opponent supplies a fixed positive
chance of an exit in each cycle. The first-exit time has a uniform
geometric tail. Bounded-payoff verification up to that exit, followed by
induction through smaller survivor sets, proves optimality against
arbitrary unilateral deviations.

### A compact response numerator

For actor \(i\), traverse the other actors in cyclic order before
returning to \(i\). Let

\[
Q_i=\prod_{h\ne i}q_h,\qquad
E_i=\sum_{h\ne i}
\left(\prod_{\ell\text{ before }h\text{ after }i}q_\ell\right)
p_h\sum_jx_{hj}d_i^{hj}.
\]

The scalar

\[
R_i=r_i(1-Q_i)-E_i
\tag{8}
\]

compares a best shot with waiting. On a proper profile using only
maximizing targets, the response conditions are

\[
s_iR_i\ge0,\qquad (1-s_i)R_i\le0.
\tag{9}
\]

Thus passing requires \(R_i\le0\), full shooting requires \(R_i\ge0\),
and partial shooting requires equality. Add (5) for all passing and
(6)'s active-player safeguard for sole activity. This is a division-free
finite polynomial characterization for any number of perfect shooters.

## 4. A whole-game system of degree at most two

Keep the lower values as **shared variables** instead of substituting
rational functions repeatedly. For every nonterminal \(S\), actor
\(i\in S\), and original player \(k\), impose

\[
V_k^{S,i}
=(1-p_i s_i^S)V_k^{S,i^+}
+p_i\sum_{j\ne i}x^S_{ij}
V_k^{S\setminus\{j\},\operatorname{next}(i)}.
\tag{10}
\]

The singleton values are \(V_k^{\{j\},j}=u_k(\{j\})\). Include the
simplex constraints and all Bellman inequalities (7) at every nonterminal
state. Finally include the following implications:

\[
\sum_{i\in S}s_i^S=0
\quad\Longrightarrow\quad
V_k^{S,i}=u_k(S)\quad\text{for all }i,k,
\tag{11}
\]

\[
\sum_{h\in S\setminus\{i\}}s_h^S=0
\quad\Longrightarrow\quad
V_i^{S,i}\ge u_i(S).
\tag{12}
\]

Each implication is a disjunction with a strict positive-activity
condition. No enumeration of all activity sets is necessary.

**Whole-game theorem.** Projecting the solutions of (10)--(12), the
simplex constraints, and (7) onto strategy coordinates gives exactly
the complete stationary MPE set.

To prove this, induct on \(|S|\). In a proper stage, (10) has the unique
actual value (4); in an all-pass stage, (11) supplies the actual value.
The inequalities and (12) are exactly the three cases in Section 3.
Sharing every lower-state variable enforces a single consistent policy
and value for every entry route.

For fixed accuracies, all polynomials have degree at most two in
strategy probabilities, values, and optional utility parameters.
Consequently, for rational or real algebraic inputs, real quantifier
elimination supplies a finite exact decision procedure for existence and
an exact semialgebraic description of all equilibria. This is a
characterization and decidability result, not a claim that elimination
will be inexpensive.

The optional module [n_player_mixed.py](../n_player_mixed.py) implements
the formula compiler and exact algebraic evaluation/verification. It
does not itself run a general quantifier-elimination engine.

## 5. Exact recursive algorithms

### Enumerate every complete pure equilibrium

Process survivor sets in increasing size. Given a consistent lower
selection, actor \(i\) need only choose among passing and \(T_i\).
This reduces a stage's raw \(m^m\) candidates to

\[
\prod_{i\in S}(1+|T_i|),
\]

which is \(2^m\) when every maximizing target is unique. Test every
candidate against permanent changes of each player's row, including
permanent passing. Keep every surviving choice and backtrack through
the full subset lattice.

Different parents must use the **same** choice on a shared child set.
Independent choices of lower values for each parent would generally
describe a history-dependent policy rather than a stationary one.

[n_player.py](../n_player.py) implements this as a lazy depth-first
enumerator. Exhausting it gives every pure stationary MPE. An empty
result excludes pure equilibria only; mixed equilibria may remain.
An explicit `max_results` truncates the search and does not establish
uniqueness.

### Compute a global best response

Against fixed stationary mixed opponents, a player has a **pure
stationary best response simultaneously from every physical state**.
This does not require stationary equilibrium to exist.

Process subsets increasingly, using the player's already optimized
values on smaller sets. At a set containing \(i\), let \(Q_i,E_i\) be
the opponents' return probability and expected exit contribution as in
Section 3, with those optimized lower values.

If \(Q_i<1\), permanent passing gives

\[
B_{\rm pass}=\frac{E_i}{1-Q_i}.
\]

Repeatedly shooting a fixed target \(j\) gives

\[
B_j=
\frac{p_i d_i^{ij}+(1-p_i)E_i}
{1-(1-p_i)Q_i}.
\tag{13}
\]

Choose a maximizing pure action. With fixed opponents, the value of an
arbitrary stationary row is a linear-fractional function with positive
denominator; its maximum is attained at one of these pure actions.
Uniform first exit proves that no history-dependent response improves
on it. If \(Q_i=1\), compare \(u_i(S)\) with the successful-hit values
\(d_i^{ij}\) instead. These cover permanent passing and eventual
shooting, including signed payoffs.

Starting at another actor adds a fixed prefix payoff and a nonnegative
multiple of the own-turn value, so the same maximizing row is optimal
for every starting actor. Induction gives the complete best response.
The implementation also returns its gain over the supplied profile at
every physical state.

### Enumerate every fixed-continuation mixed stage

For rational lower values, the complete mixed-stage solver is
[n_player_mixed_stage.py](../n_player_mixed_stage.py). A response pattern
labels each player as passing, firing fully, or indifferent. The complete
union uses at most \(3^m\) patterns; target mixtures remain continuous
coordinates within each resulting polytope.

For \(Q>0\), use first-cycle flows
\(z_{ij}=P_i p_i x_{ij}\), where \(P_i\) is the probability of reaching
\(i\)'s turn in a reference cycle without a hit. They satisfy
\(\sum_{i,j}z_{ij}=1-Q\). Capacities and response conditions are linear
in the flow variables for a fixed \(Q\); exact scalar projection
describes all permissible intervals and isolated algebraic values of
\(Q\).

For \(Q=0\), at least one perfect shooter fires fully. A single
reference-cycle flow could conceal the actions after that certain hit.
Instead, cut the cycle immediately after every full perfect shooter.
Each resulting block ends at the next such shooter and has its own
first-hit flows summing to one. Responses within a block depend on its
remaining tail; a full perfect shooter's waiting response depends on the
next block. All these conditions are linear. Strict capacity guards
identify exactly which perfect shooters fire fully and keep recovery
prefixes positive.

This yields a finite union of one-parameter flow polytopes for \(Q>0\)
and rational block-flow polytopes for \(Q=0\), with all-pass included
separately. Preserve all vertices of the closed polytopes: an individually
excluded vertex can occur in a valid convex combination. Stored strict
guards test the combination, and the admissible barycenter gives a
default sample. The [complete proof and API](n-player-mixed-stages.md)
cover several perfect shooters, tied targets, signed utilities, and
off-path actions. Stage-level completeness remains conditional on the
supplied consistent lower continuation values.

### Size of the explicit problem

The numbers below include all survivor subsets, not only those reached
from one initial state:

\[
\begin{aligned}
\text{nonterminal physical states}&=n(2^{n-1}-1),\\
\text{shot-probability coordinates}&=n(n-1)2^{n-2},\\
\text{raw survivor-set utilities}&=n(2^n-1).
\end{aligned}
\tag{14}
\]

The complete raw pure-policy space has size
\(\prod_{m=2}^n m^{m\binom nm}\). In contrast, the best-response
dynamic program for one player makes
\((n+1)2^{n-2}-1\) row-action comparisons before any pruning; this
count does not include the arithmetic cost of each comparison.

For a fixed profile, the utility-region method uses
\(n(n+1)2^{n-2}-n\) linear permanent-deviation inequalities before
removing redundant ones. See
[survivor_utility_regions.py](../survivor_utility_regions.py).

| Players | Nonterminal states | Shot coordinates | Raw utilities | Utility-region inequalities |
|---:|---:|---:|---:|---:|
| 3 | 9 | 12 | 21 | 21 |
| 4 | 28 | 48 | 60 | 76 |
| 5 | 75 | 160 | 155 | 235 |
| 6 | 186 | 480 | 378 | 666 |
| 8 | 1,016 | 3,584 | 2,040 | 4,600 |
| 10 | 5,110 | 23,040 | 10,230 | 28,150 |

The unrestricted utility table itself is exponential in \(n\). No
polynomial-in-\(n\) tractability claim is implied by these constructions.

## 6. Existence results that do extend

### Universal passing

The complete profile that passes at every nonsingleton state is an MPE
if and only if

\[
u_i(S)\ge u_i(S\setminus\{j\})
\quad\text{for every }i,j\in S,\ i\ne j.
\tag{15}
\]

These are the local all-pass tests (5) with peaceful continuations.
They also imply that sequential unilateral eliminations cannot help.
For survival-only utilities \(u_i(S)=\mathbf1_{\{i\in S\}}\), universal
passing gives every initially living player its maximum possible payoff.
It is therefore an equilibrium and Pareto-optimal for every \(n\).

### Common-interest utilities

Suppose \(u_i(S)=a_iw(S)+b_i\) with \(a_i>0\). Then a pure stationary
MPE exists for every \(n\). Define

\[
M(S)=\max_{\varnothing\ne T\subseteq S}w(T).
\]

If \(w(S)=M(S)\), everyone passes. Otherwise choose a proper maximizing
\(T\subset S\), a target \(j\in S\setminus T\), and a shooter
\(i\in T\). Only \(i\) shoots \(j\). A hit occurs almost surely and
leaves \(M(S\setminus\{j\})=M(S)\). Repeat the same construction at
the smaller state. At most \(|S|-1\) eliminations lead almost surely to
an outcome with common value \(M(S)\). Every player obtains its absolute
feasible maximum \(a_iM(S)+b_i\), ruling out every unilateral deviation.

### A general weighted separation criterion

Fix smaller equilibrium continuations and project their successful-hit
vectors onto the living players. Let

\[
D=\{d^{ij}:i\in S,\ j\in T_i\}.
\]

If

\[
\boxed{\operatorname{conv}(D)\cap
\{v:v_i\ge r_i\ \forall i\in S\}=\varnothing,}
\tag{16}
\]

then a stationary extension exists with at least two active shooters.
Equivalently, there is a nonnegative vector \(w\) with

\[
\sum_iw_ir_i>\max_{d\in D}\sum_iw_id_i.
\tag{17}
\]

This is a finite linear feasibility/separation test. It is sufficient,
not necessary, and applies to arbitrary finite utilities, including
signed payoffs and any current coexistence vector.

Here is the mechanism. Require every player to fire with probability at
least \(\varepsilon>0\). The resulting continuous row game has convex
best-response sets, hence an equilibrium. Take a convergent sequence as
\(\varepsilon\downarrow0\), including its bounded value vectors. An
all-pass limit would have a common value in \(\operatorname{conv}(D)\)
dominating \(r\). A sole-active limit would have the same property.
Both contradict (16). The limit therefore has at least two active
shooters, and Section 3 verifies it for the unperturbed game. The full
proof, including constrained-game existence and limiting incentives, is
in [the nonexistence and existence-criterion note](n-player-nonexistence.md).

Under sole-survivor utilities and terminating lower continuations,
every \(d\in D\) is a probability vector. Thus \(\sum_i r_i>1\)
is the special case \(w=(1,\ldots,1)\). This is the mechanism used in
the established four-player existence proof.

### Robust termination preserves equilibria when draw values change

If a baseline equilibrium has at least two active shooters at every
nonsingleton survivor set, any unilateral deviation still leads almost
surely to a singleton. Changing all nonsingleton utilities therefore
leaves every unilateral payoff comparison unchanged. The same holds
after a positive affine transformation of each player's singleton
utilities. This invariance is valid for every \(n\), conditional on
having such a profile.

## 7. Existence cannot hold for all permitted utility tables

Take three players in order \(A,B,C\), accuracies

\[
(p_A,p_B,p_C)=(3/4,4/5,9/10),
\]

and singleton payoff vectors

\[
u(A)=(1,1/4,0),\qquad
u(B)=(0,1,1/4),\qquad
u(C)=(1/4,0,1).
\tag{18}
\]

Every nonsingleton payoff is zero. Each player strictly prefers its own
sole survival, and all payoffs lie in \([0,1]\). Every duel uniquely
prescribes mutual shooting. Nevertheless, the truel has **no stationary
mixed MPE**.

The unique maximizing targets are \(A\to B\), \(B\to C\),
\(C\to A\). Let \(r_i\) be the own-shot value, \(a_i\) the value
after the next actor's successful shot, and \(b_i\) after the preceding
actor's successful shot. Exact calculation gives
\(b_i<r_i<a_i\) and

\[
\prod_i\frac{a_i-r_i}{r_i-b_i}
=\frac{527527}{170752}>1.
\tag{19}
\]

Zero-, one-, and two-active profiles fail individual response conditions.
If all three are active, put \(h_i=p_is_i>0\). Their necessary response
inequalities multiply to

\[
\prod_i(1-h_i)\ge
\prod_i\frac{a_i-r_i}{r_i-b_i}>1,
\]

which is impossible. The
[full proof and symmetric phase diagram](n-player-nonexistence.md) are
accompanied by the standard-library exact certificate
[cyclic_nonexistence.py](../certificates/cyclic_nonexistence.py).

For every \(n>3\), retain this three-player physical subgame and add
players with positive distinct accuracies and utilities satisfying the
same preference restrictions. An MPE of the larger game would restrict
to an equilibrium of this subgame, which is impossible. Thus the
universal stationary-existence assertion fails for every \(n\ge3\).
This argument concerns complete MPE, not equilibrium from one selected
initial state with arbitrary off-path prescriptions. It makes no
nonexistence claim for history-dependent equilibrium profiles.

## 8. Exact five- and six-player baseline examples

The executable [n_player_examples.py](../examples/n_player_examples.py)
enumerates complete pure profiles and verifies them with the independent
general core. In these examples all survivor-set utilities are the
sole-survivor baseline. The
[complete exact output](../examples/n_player_equilibria.json) records all
lower policies and the values for every rotated starting shooter.

### Five players

For \(p=(1/5,2/5,3/5,4/5,1)\), order \(ABCDE\), there is exactly
one **complete pure** stationary MPE. At the full population it prescribes

\[
A:\mathrm{pass},\quad B\to E,\quad C\to B,\quad D\to E,\quad E\to D.
\]

Starting with \(A\), the winning vector is

\[
\left(
\frac{69548459826479}{249402557421875},
\frac{25221866144}{117365909375},
\frac{4416835716}{13952590625},
\frac{54784}{345575},
\frac{12168}{390625}
\right),
\]

approximately \((0.278860,0.214899,0.316560,0.158530,0.031150)\).
The exhaustive claim concerns pure complete profiles; uniqueness among
all stationary mixed profiles has not been asserted.

### Six players

For \(p=(1/6,1/3,1/2,2/3,5/6,1)\), order \(ABCDEF\), a complete
pure MPE has full-population actions

\[
A\to F,\quad B\to A,\quad C\to F,\quad D\to C,\quad E\to F,\quad F\to E.
\]

The example explicitly requests the first complete equilibrium; it does
not exhaust the six-player equilibrium set. Both examples include every
lower survivor-set policy, not just the displayed top-level actions.

### Why the four-player existence bound does not automatically extend

For the five-player baseline game
\(p=(91/100,93/100,95/100,97/100,99/100)\), the program finds and
verifies a complete pure MPE with the same full-population actions as the
first five-player example. Its selected lower continuations give

\[
r\approx(0.064093,0.078712,0.081735,0.000278,0.000289),
\qquad\sum_i r_i\approx0.225107.
\]

Every coordinate is strictly below \(1/10\), checked with exact
fractions. Hence \(\sum_i r_i<1/2<1\): the four-player strict-sum bound
is false for general five-player continuations. This example **has** an
equilibrium; it identifies a limitation of that proof mechanism.

## 9. Software and reproducibility

The pure solver and certificates use the Python standard library:

```bash
python examples/n_player_examples.py
python examples/n_player_examples.py --json
python certificates/cyclic_nonexistence.py
python -m unittest discover -s tests -v
```

Basic use:

```python
import survivor_utilities as games
from n_player import iter_pure_equilibria, best_response

utilities = games.utility_table(5, lambda i, S: int(S == frozenset((i,))))
game = games.build_game(("1/5", "2/5", "3/5", "4/5", "1"), utilities)
equilibrium = next(iter_pure_equilibria(game, max_results=1))
assert games.is_equilibrium(game, equilibrium.profile)
response = best_response(game, equilibrium.profile, "A")
assert all(gain == 0 for gain in response.gains.values())
```

The optional algebraic compiler requires SymPy:

```python
from n_player_mixed import compile_game, compile_stage, evaluate

system = compile_game(game)
assert system.contains(equilibrium.profile)
preference_system = compile_game(game, symbolic_utilities=True)
# preference_system.formula keeps the complete utility table symbolic.
```

`compile_stage` also accepts exact algebraic lower value vectors. `evaluate`
and the certificate checkers retain eliminated-player coordinates and
accept exact real algebraic strategy probabilities. The complete
[mixed-stage interface](../n_player_mixed_stage.py) projects fixed rational
stages with any number of perfect shooters. Its predecessor,
[survivor_utility_mixed.py](../survivor_utility_mixed.py), remains available
for at most one perfect shooter. Neither stage-level interface jointly
projects lower-equilibrium selectors.

## 10. Scope and the remaining baseline question

We now have exact arbitrary-player equilibrium characterization, complete
pure enumeration, global unilateral best responses, algebraic candidate
verification, and structured all-player existence results. General
utilities can prevent stationary existence, even with strict preference
for own sole survival and zero draw values.

For the sole-survivor baseline **with passing permitted**, the universal
existence problem for arbitrary \(n\) is not settled here. Neither the
arbitrary-utility counterexample nor the failure of the strict-sum bound
settles it. The exact five- and six-player constructions are verified
instances, not a universal existence proof.

The rule allowing deliberate missing matters when comparing literature.
Mastrakoulis and Kehagias, *Static Nuel Games with Terminal Payoff*
(2025 chapter; [2024 preprint](https://arxiv.org/abs/2409.01681)),
Proposition 4.2 and Algorithm 3, establish pure stationary existence
by induction for a model in which every surviving actor must shoot.
Their introduction explicitly excludes abstention. That theorem does not
directly resolve the passing game studied here.

Indeed, without passing, a short recursive construction works: every
\(s_i=1\), so cycle miss probabilities are independent of target choices;
each actor simply chooses a target maximizing its successful-hit
continuation value. Positive accuracies force termination under all
deviations. Induction therefore constructs a pure stationary MPE even
with arbitrary preferences over singleton winners. Allowing passing
adds the endogenous firing-rate and nontermination issues analyzed above.

The smaller-game stopping reduction for n-uels with abstention is already
explicit in [Solan and Vieille (2003)](https://www.math.tau.ac.il/~eilons/deterministic4.pdf).
Their time-dependent approximate SPE result does not imply exact
physical-state stationary existence. Zeephongsekul's 1991 n-uel chapter
announces stationary mixed existence and is described as discounted by
[Kehagias (2023), Introduction and reference 10](https://www.mdpi.com/2073-4336/14/5/62).
Its full assumptions have not been inspected. See the
[literature audit](literature-review.md) for access limits and precise
comparisons. No novelty or literature-wide open-problem claim is made.
