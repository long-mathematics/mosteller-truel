# Stationary nonexistence despite strict preference for sole survival

This note gives an exact obstruction to stationary Markov-perfect equilibrium
for cyclic elimination games with arbitrary survivor-set utilities. Every
player strictly prefers its own sole survival, all utilities lie in
\([0,1]\), and every draw has value zero. Nevertheless a stationary equilibrium
may fail to exist. The smallest possible player count is three, and the
obstruction embeds into every larger player count.

A symmetric one-parameter accuracy family is classified completely: as
accuracy rises, its unique equilibrium changes from full shooting to partial
shooting and then disappears. An explicit nearby example has positive,
pairwise-distinct, imperfect accuracies.

The results concern stationary behavioral profiles verified against arbitrary
unilateral deviations. They make no assertion about existence or
nonexistence of unrestricted history-dependent equilibria. No novelty claim
is made.

**Literature position.** Generalized truel stationary nonexistence is already
announced by [Kilgour (1977)](https://doi.org/10.1007/BF01774660).
At perfect accuracy and \(t=1/3\), the reduced cycle below has exit vectors
\((1/3,0,1),(1,1/3,0),(0,1,1/3)\), exactly the known obstruction in
[Ummels (2010), Proposition 3.13 and Figure 3.3, p. 63](https://publications.rwth-aachen.de/record/63898/files/3451.pdf),
also appearing up to scaling in Solan–Vieille (2003), Example 1.
The imperfect-accuracy realizations and parameter classification require
separate priority comparison. Kilgour's full assumptions have not yet been
inspected; see the [literature review](literature-review.md).

## 1. Utility table and physical rules

Players \(A,B,C\) act in the fixed cycle \(A,B,C\), skipping eliminated
players. On each turn, a player passes or shoots another survivor with its
given positive accuracy. Shots are independent.

Choose \(0<t<1/2\). The singleton utility vectors are

\[
u(A)=(1,t,0),\qquad
u(B)=(0,1,t),\qquad
u(C)=(t,0,1),
\tag{1}
\]

and every nonsingleton survivor set has utility vector zero.

Thus each player strictly prefers its own sole survival. If eliminated,
\(A\) prefers \(C\) to \(B\), \(B\) prefers \(A\) to \(C\), and \(C\)
prefers \(B\) to \(A\). These secondary preferences form a cycle.

Every duel has a unique stationary equilibrium: both players shoot.
Each survivor strictly prefers its own singleton outcome to the other's,
and the pair's coexistence payoff is zero. This fixes the full
three-coordinate values of every lower continuation, including the
preferences of the eliminated player.

For a successful shot \(i\to j\), let \(d^{ij}\) be the vector of expected
utilities in the resulting duel, starting with the next surviving player.
Every equilibrium shot must maximize the shooter's own coordinate of this
vector.

## 2. A cyclic obstruction lemma

Suppose the unique maximizing targets are

\[
A\to B,\qquad B\to C,\qquad C\to A.
\tag{2}
\]

Index players cyclically, so that \(i+1\) is the next player and \(i-1\)
the preceding player. Let \(D^i\) be the continuation vector when \(i\)'s
prescribed shot succeeds, and define

\[
r_i=D_i^i,\qquad
a_i=D_i^{i+1},\qquad
b_i=D_i^{i-1}.
\]

Assume

\[
0<r_i,\qquad b_i<r_i<a_i
\quad\text{for every }i,
\tag{3}
\]

and put

\[
\kappa_i=\frac{a_i-r_i}{r_i-b_i}>0.
\tag{4}
\]

### Theorem 1: exact sufficient nonexistence criterion

If

\[
\boxed{\prod_i\kappa_i\ge1,}
\tag{5}
\]

the truel has no stationary Markov-perfect equilibrium.

### Proof

Let \(s_i\) be the probability that player \(i\) fires at its unique
maximizing target. Write \(h_i=p_i s_i\) and \(q_i=1-h_i\).

Against the other two stationary rows, the successful-shot-versus-waiting
comparison has numerator

\[
R_i
=
(r_i-a_i)h_{i+1}
+
q_{i+1}(r_i-b_i)h_{i-1}.
\tag{6}
\]

For an active player, equilibrium requires \(R_i\ge0\). If that player
also passes with positive probability, equality is required. For a
permanent passer, equilibrium requires \(R_i\le0\).

All passing is impossible because each \(r_i>0\), while coexistence gives
zero.

If only player \(i\) is active, player \(i+1\)'s eventual payoff is
\(b_{i+1}<r_{i+1}\). Shooting is a profitable deviation for that passer.

If exactly two players are active, choose the active \(i\) whose next
player is active and whose previous player passes. Equation (6) then
gives \(R_i=(r_i-a_i)h_{i+1}<0\), contradicting activity.

If all three are active, (6) implies

\[
q_{i+1}h_{i-1}\ge\kappa_i h_{i+1}.
\]

Multiplying the three inequalities and canceling the positive product of
hit rates yields

\[
Q:=q_Aq_Bq_C\ge\prod_i\kappa_i\ge1.
\]

But \(Q<1\) when any player is active. This final contradiction exhausts
all possible activity patterns. \(\square\)

The lemma is an analytic certificate; it does not infer nonexistence merely
from failure to find a pure equilibrium. Strict inequalities in (3) and
\(\prod\kappa_i>1\) persist under small perturbations of the exit vectors.

## 3. Complete symmetric accuracy family

Now suppose all three accuracies equal \(p\in(0,1]\). A duel has denominator
\(p+p-p^2=p(2-p)\). Direct evaluation gives

\[
r=\frac{1-p+t}{2-p},\qquad
a=\frac1{2-p},\qquad
b=\frac{t(1-p)}{2-p}.
\tag{7}
\]

The target cycle (2) is strict: shooting the other target has own value
\((1-p)/(2-p)\), less than \(r\) by \(t/(2-p)\).

For every \(p>0\), \(r>b\). If \(p>t\), also \(a>r\), and

\[
\kappa=\frac{a-r}{r-b}
=\frac{p-t}{1-p+tp}.
\tag{8}
\]

Define the two accuracy thresholds

\[
p_0(t)
=
\frac{3-t-\sqrt{5-6t+5t^2}}{2(1-t)},
\qquad
p_1(t)=\frac{1+t}{2-t}.
\tag{9}
\]

For \(0<t<1/2\),

\[
0<t<p_0(t)<p_1(t)<1.
\]

### Theorem 2: complete stationary classification

The unique duel continuations are mutual shooting, and all equilibrium
truel shots use the cycle (2). The truel's complete stationary equilibrium
classification is:

| Accuracy | Stationary equilibrium |
|---|---|
| \(0<p\le p_0(t)\) | Unique: all players fire on every turn. |
| \(p_0(t)<p<p_1(t)\) | Unique: all players use the same strictly interior firing probability \(\displaystyle s=\frac{1+t-(2-t)p}{p[1-(1-t)p]}\). |
| \(p_1(t)\le p\le1\) | No stationary equilibrium. |

Every equilibrium in the first two rows is a complete stationary
Markov-perfect equilibrium of the truel, including all duel subgames.

### Proof

**All three players must be active.** All passing and one-active profiles
are ruled out exactly as above because \(r>0\) and \(r>b\). If \(p>t\),
two-active profiles fail by the preceding lemma. If \(p\le t\), the inactive
player in a two-active profile has

\[
R_i=(r-a)h_{i+1}+q_{i+1}(r-b)h_{i-1}>0,
\]

because \(p\le t<1\), \(q_{i+1}>0\), \(r-a\ge0\), and \(r-b>0\).
It therefore cannot pass.

**If \(p\le t\), all players fire fully.** With all three active, the
same expression is strictly positive for each player, forcing full
shooting.

For \(p>t\), write \(q=1-p\). The response conditions become

\[
q_{i+1}h_{i-1}\ge\kappa h_{i+1}
\tag{10}
\]

for each active player, with equality when \(h_i<p\).

**All full shooting.** Substitution \(h_i=p\) shows that full shooting is
an equilibrium exactly when \(\kappa\le1-p\).

**Exactly one player partially fires.** Its indifference condition involves
the two full shooters and forces \(\kappa=1-p=q\). If its hit rate is
\(h_i<p\), one of the full shooters has response numerator proportional to
\(q(h_i-p)<0\), a contradiction. At \(p=1\), the purported indifference
would require \(\kappa=0\), also impossible.

**Exactly two players partially fire.** Rotate the labels so
\(h_A<p,h_B<p,h_C=p\). Their indifference equations imply

\[
h_B=\frac{p}{p+\kappa},\qquad
h_A=\frac{\kappa p}{1-p}.
\]

For \(p<1\), the bounds \(h_A\le p\) and \(h_B\le p\) force respectively
\(\kappa\le1-p\) and \(\kappa\ge1-p\). Hence both rates equal \(p\),
contrary to partial firing. At \(p=1\), one of the indifference equations
is immediately impossible.

**All three partially fire.** Put \(w_i=1/h_i\). Their indifference equations
are

\[
w_{i+1}=1+\kappa w_{i-1}.
\]

For \(\kappa\ne1\), the unique cyclic solution is

\[
w_i=\frac1{1-\kappa},\qquad h_i=1-\kappa.
\]

It is positive and strictly below \(p\) exactly when
\(1-p<\kappa<1\). For \(\kappa=1\), summing the equations is contradictory.

Finally, \(\kappa=1-p\) is equivalent to

\[
(1-t)p^2-(3-t)p+(1+t)=0,
\]

whose unique root in \((0,1)\) is \(p_0(t)\). The equality \(\kappa=1\)
is equivalent to \(p=p_1(t)\). These thresholds give the table.
At least two players remain active after any unilateral deviation at the
truel stage, and both players shoot in every duel. The standard bounded
first-exit verification therefore proves optimality against arbitrary
unilateral deviations. \(\square\)

### The especially simple value \(t=1/4\)

Here

\[
p_0=\frac{11-\sqrt{61}}6,\qquad p_1=\frac57,
\]

and the strictly mixed firing probability is

\[
\boxed{s(p)=\frac{5-7p}{p(4-3p)}.}
\tag{11}
\]

For instance, \(p=2/3\) has the unique equilibrium firing probability
\(s=1/4\). At and above \(p=5/7\), there is no stationary equilibrium.

As \(p\uparrow p_1\), the equilibrium firing probability decreases to zero,
but each player's own-turn value tends to

\[
\frac{1+t}{3}>0.
\]

The limiting all-pass profile instead has value zero. This discontinuity
explains why a compactness argument based only on convergent stationary
strategies cannot establish exact stationary existence. No positive
draw payoff is involved.

## 4. A distinct-accuracy, all-imperfect counterexample

Equal accuracies are not responsible for the obstruction. Keep \(t=1/4\)
and choose

\[
\boxed{(p_A,p_B,p_C)=\left(\frac34,\frac45,\frac9{10}\right).}
\tag{12}
\]

The complete successful-hit continuation vectors are:

| Successful shot | \(d_A\) | \(d_B\) | \(d_C\) |
|---|---:|---:|---:|
| \(A\to B\) | \(4/13\) | \(1/52\) | \(12/13\) |
| \(A\to C\) | \(3/19\) | \(67/76\) | \(4/19\) |
| \(B\to A\) | \(45/196\) | \(4/49\) | \(46/49\) |
| \(B\to C\) | \(15/19\) | \(31/76\) | \(1/19\) |
| \(C\to A\) | \(9/196\) | \(40/49\) | \(19/49\) |
| \(C\to B\) | \(43/52\) | \(5/26\) | \(3/13\) |

The unique maximizing targets are again \(A\to B,B\to C,C\to A\).
The obstruction data are:

| Player | \(r_i\) | \(a_i\) | \(b_i\) |
|---|---:|---:|---:|
| \(A\) | \(4/13\) | \(15/19\) | \(9/196\) |
| \(B\) | \(31/76\) | \(40/49\) | \(1/52\) |
| \(C\) | \(19/49\) | \(12/13\) | \(1/19\) |

All three satisfy \(b_i<r_i<a_i\), and in fact

\[
a_A+b_A-2r_A=\frac{10651}{48412}>0,
\]

\[
a_B+b_B-2r_B=\frac{957}{48412}>0,
\]

\[
a_C+b_C-2r_C=\frac{2423}{12103}>0.
\]

Thus each \(\kappa_i>1\). Their product is exactly

\[
\prod_i\kappa_i=\frac{527527}{170752}>1.
\tag{13}
\]

Theorem 1 proves nonexistence of every stationary equilibrium, including
all mixtures. The strict target and response inequalities show that the
obstruction persists on an open neighborhood of these accuracy and utility
parameters, while retaining zero draw payoffs if those are held fixed.

The exact mixed-stage solver independently projects all 27 P/F/I support
systems and returns no proper cells and no all-pass equilibrium. That
computation corroborates the analytic certificate; it is not the proof's
only basis.

## 5. Consequences for arbitrary numbers of players

### Minimal player count

With two positive-accuracy players, strict preference for own sole
survival and zero draw utility imply the unique stationary equilibrium of
mutual shooting. Therefore three is the smallest player count at which
the preceding preference restrictions can coexist with stationary
nonexistence.

### Embedding into every \(n\ge3\)

For any finite \(n\ge3\), retain the utility vectors (1) on singleton
outcomes \(A,B,C\), assign zero to every nonsingleton outcome, and give
each additional player utility one for its own singleton and zero for all
other outcomes. Set the original players' utility to zero when an added
player is the sole survivor.

Choose positive, pairwise-distinct accuracies for the extra players,
different from (12), and a cyclic order whose restriction to \(A,B,C\)
is \(A,B,C\).

Every player still strictly prefers its own sole survival, all utilities
belong to \([0,1]\), and all draws have value zero. Nevertheless the
physical subgame with survivor set \(\{A,B,C\}\) has no stationary
equilibrium. Hence the full \(n\)-player game has no stationary
Markov-perfect equilibrium.

This conclusion uses equilibrium from every physical state, including
states that a proposed initial-state profile might avoid. It is not a
claim about initial-state-only Nash equilibrium.

### Relation to the baseline existence results

This obstruction changes singleton preferences according to the identity
of another winner. It does not contradict the earlier existence theorem
for singleton payoffs

\[
u_i(\{i\})=W_i,\qquad
u_i(\{j\})=L_i\quad(j\ne i),\qquad W_i>L_i.
\]

The common losing payoff \(L_i\) is essential to that reduction to the
sole-survivor model. Under strict preference for own victory alone,
the three-player obstruction shows that no universal stationary
existence theorem can hold.

It also does not settle the separate question of stationary existence for
the pure sole-survivor baseline at every player count. The general
recursive characterization remains valid even when the equilibrium
correspondence is empty.

## 6. Exact certificate

[The standard-library certificate](../certificates/cyclic_nonexistence.py)
computes the lower duel values, checks the strict cyclic target choices,
and verifies (3)--(5) exactly using fractions. It also implements the
complete symmetric classification by rational sign comparisons, without
rounding either threshold.

Run:

~~~bash
python certificates/cyclic_nonexistence.py
~~~

[The tests](../tests/test_cyclic_nonexistence.py) check the exact distinct
counterexample, the phase boundaries, complete equilibrium verification
in the full and mixed regimes, and the embedding into a larger physical
game.

## 7. A sufficient existence theorem by weighted separation

Convex continuation geometry and complementarity have antecedents in
[Solan (2005)](https://www.math.tau.ac.il/~eilons/stationary7.pdf) and
[Solan and Solan (2020)](https://arxiv.org/pdf/1707.02598).
Their turn structures and approximate-equilibrium conclusions differ from
the exact cyclic-stage result proved here. The
[literature comparison](literature-review.md) does not certify this
particular theorem as new.

The obstruction above rules out a universal stationary existence theorem
for arbitrary survivor-set utilities. A useful sufficient condition still
applies to any number of players, with arbitrary finite real payoffs and
positive accuracies. It certifies an equilibrium with at least two active
players, so the current coexistence payoff is irrelevant to that
equilibrium and to every unilateral deviation from it.

### Fixed-stage data

Fix a survivor set \(S\), with \(m=|S|\ge2\), and a consistent selection
of stationary Markov-perfect equilibria on every proper survivor subset.
For each possible successful shot \(i\to j\), let \(d^{ij}\) be the
resulting full utility vector, including the value of the correct next
turn in the smaller survivor set. Define

\[
r_i=\max_{j\in S\setminus\{i\}}d_i^{ij},
\qquad
T_i=\operatorname*{argmax}_{j\in S\setminus\{i\}}d_i^{ij}.
\tag{15}
\]

Let \(D\) be the finite collection of all these preferred-shot exit
vectors, restricted to the currently living players:

\[
D=\{d^{ij}|_S:i\in S,\ j\in T_i\}\subseteq\mathbb R^S.
\tag{16}
\]

Coordinates for previously eliminated players remain necessary in the
full recursive calculation, but they do not enter the condition below.

### Theorem 3: weighted-separation existence criterion

Suppose some nonzero vector \(w\in\mathbb R_{\ge0}^S\) satisfies

\[
\boxed{
\sum_{i\in S}w_i r_i
>
\max_{d\in D}\sum_{i\in S}w_i d_i.
}
\tag{17}
\]

Then, for every current survivor-set utility vector \(u(S)\), there is a
stationary equilibrium extension to all turn states with survivor set
\(S\). At least two players have positive firing rates. The extension is
optimal against arbitrary unilateral deviations, including deviations
that depend on the complete history.

The equilibrium can be chosen with one fixed target \(t_i\in T_i\) for
each player: randomizing whether to fire may be necessary, but target
randomization is not necessary for this existence conclusion.

Condition (17) is equivalent to

\[
\operatorname{conv}(D)
\cap
\bigl(r+\mathbb R_{\ge0}^S\bigr)
=\varnothing.
\tag{18}
\]

Thus the geometric condition says that no convex combination of
preferred-shot exit vectors gives every living player at least its own
best successful-shot value.

### Proof

**Step 1: equilibria with a small minimum firing rate.** Choose an
arbitrary target \(t_i\in T_i\) for each player and write
\(d^i=d^{it_i}\). For \(0<\varepsilon<1\), consider the auxiliary
finite-player normal-form game in which player \(i\) chooses a stationary
firing probability \(s_i\in[\varepsilon,1]\), always targeting \(t_i\)
when it fires. Its payoff is its actual expected utility starting from
its own turn in \(S\), followed by the fixed lower continuations.

Every such profile exits \(S\) almost surely. The same is true after any
unilateral change within these strategy intervals, since at least one
unchanged opponent has a positive firing rate. All values are continuous
functions of the strategy profile.

More explicitly, fix the other players' choices. Let \(P_i<1\) be the
probability of returning from the next player's turn to \(i\)'s turn
before any shot succeeds. Let \(z_i\) be player \(i\)'s unconditioned
expected exit payoff accumulated before that return. Both quantities are
independent of \(s_i\). With \(h_i=p_i s_i\), the own-turn payoff is

\[
F_i(s_i)=
\frac{h_i r_i+(1-h_i)z_i}{1-(1-h_i)P_i}.
\tag{19}
\]

Its denominator is strictly positive. A linear-fractional function of
one real variable with positive denominator is monotone or constant,
so \(F_i\) is quasiconcave and its maximizer set is convex. Compactness
and continuity give nonempty compact best-response sets and upper
hemicontinuity; their product therefore has a fixed point by Kakutani's
theorem. Denote such an auxiliary equilibrium by \(s^{\varepsilon}\).

Optimality from the actor's own turn is sufficient for optimality from
any starting turn against the fixed opponents: before the first visit to
that actor, both the exit probabilities and exit payoffs are independent
of its row. The own-turn value is the only part that its row can change.

For later use, write \(V^i\) for the full continuation vector at player
\(i\)'s turn, and \(i^+\) for the next surviving player in the cycle.
The derivative in (19) has the same sign as

\[
r_i-V_i^{i^+}.
\tag{20}
\]

Indeed, if \(L_i=1-(1-h_i)P_i\), direct differentiation gives
\(F_i'(s_i)=p_i[(1-P_i)r_i-z_i]/L_i^2\), whereas
\(r_i-V_i^{i^+}=[(1-P_i)r_i-z_i]/L_i\).

**Step 2: exclude convergence to universal passing.** Take
\(\varepsilon_k\downarrow0\) and a subsequence of auxiliary equilibria
with \(s^k\to s\). Every turn value \(V^{i,k}|_S\) is a convex
combination of the fixed preferred exit vectors. In particular these
vectors are bounded and belong to \(\operatorname{conv}(D)\).

Suppose that \(s=0\). The exact recurrence is

\[
V^{i,k}-V^{i^+,k}
=p_i s_i^k\bigl(d^i-V^{i^+,k}\bigr).
\tag{21}
\]

Its right side tends to zero. Passing to a further subsequence, all the
turn value vectors therefore have the same limit \(v\), with
\(v|_S\in\operatorname{conv}(D)\).

For every \(i\), eventually \(s_i^k<1\), so increasing its firing rate
is feasible in the auxiliary game. Optimality and (20) imply
\(r_i\le V_i^{i^+,k}\). On taking limits, \(v_i\ge r_i\) for every
\(i\in S\). This contradicts (18). Hence the limiting strategy has at
least one active player, and

\[
Q(s)=\prod_{i\in S}(1-p_i s_i)<1.
\tag{22}
\]

**Step 3: pass the best-response inequalities to the limit.** Values
depend continuously on strategies wherever \(Q<1\). If \(s_i>0\),
then \(s_i^k>\varepsilon_k\) eventually, so reducing its firing rate is
feasible and auxiliary optimality implies
\(r_i\ge V_i^{i^+,k}\). If \(s_i<1\), increasing its firing rate is
eventually feasible and implies the reverse inequality. Thus at the
limit,

\[
\begin{array}{c|c}
s_i=0 & r_i\le V_i^{i^+}\\
0<s_i<1 & r_i=V_i^{i^+}\\
s_i=1 & r_i\ge V_i^{i^+}.
\end{array}
\tag{23}
\]

Every omitted target gives its shooter at most \(r_i\), so these
inequalities also cover deviations to any other target or a mixture of
targets. Together with (21), they are the full one-step Bellman
optimality conditions at the current survivor set.

**Step 4: exclude a sole active player.** If only \(a\) were active,
that player would eventually score a successful hit. Every current turn
would then have the same value vector \(v=d^a\). The active player's
coordinate satisfies \(v_a=r_a\), and every passer's inequality in (23)
gives \(v_i\ge r_i\). Once again,
\(v|_S\in\operatorname{conv}(D)\cap(r+\mathbb R_{\ge0}^S)\), contrary
to (18). Thus at least two players are active.

**Step 5: verify arbitrary deviations.** Fix any one deviating player.
At least one unchanged opponent remains active, with a fixed positive
probability of a successful shot each time it acts. As long as the
survivor set remains \(S\), every complete cycle therefore has a fixed
positive chance of exiting \(S\), regardless of the deviator's past or
present actions. First exit has a geometric tail under every such
deviation.

The Bellman inequalities (23) make the deviator's bounded
continuation-value process a supermartingale until first exit. Stopping
there and using bounded convergence bounds the expected exit value by
its starting value. The fixed lower profiles are already equilibria
against arbitrary deviations, so after that first exit the deviator
cannot improve on the chosen lower continuation value either. This
proves optimality against arbitrary full-history deviations. The actual
coexistence payoff \(u(S)\) is never reached under the profile or any
unilateral deviation, so no restriction on that vector is required.
\(\square\)

### Equivalence, finite certification, and scope

If (17) holds, then every \(d\in\operatorname{conv}(D)\) satisfies
\(w\cdot d<w\cdot r\), while every \(x\in r+\mathbb R_{\ge0}^S\)
satisfies \(w\cdot x\ge w\cdot r\); this proves (18). Conversely,
\(\operatorname{conv}(D)\) is compact and the upper orthant is closed
and convex. If they are disjoint, strict separation gives a nonzero
linear functional with

\[
\sup_{d\in D}w\cdot d
<
\inf_{x\in r+\mathbb R_{\ge0}^S}w\cdot x.
\]

No coordinate of \(w\) can be negative, since the infimum would then
be \(-\infty\); with \(w\ge0\), that infimum is \(w\cdot r\).
This proves (17). Because the gap is strict and \(D\) is finite,
zero weights can also be perturbed slightly to obtain strictly positive
weights if desired.

The condition is an explicit finite linear feasibility problem. One may
normalize \(\sum_i w_i=1\), impose \(w_i\ge0\), and maximize \(\delta\)
subject to

\[
\delta\le\sum_i w_i(r_i-d_i)
\qquad(d\in D).
\tag{24}
\]

A positive optimal value supplies the desired certificate. For a
sole-survivor model whose selected lower continuations end in a
singleton almost surely, the exit vectors are probability distributions
on \(S\). Choosing all weights equal therefore reduces (17) to the
previous sufficient condition \(\sum_i r_i>1\). Allowing nonuniform
weights can certify stages where that unweighted inequality fails.

The criterion is sufficient, not necessary. Its failure does not imply
nonexistence. It applies to a specified, consistent selection of lower
equilibria, and different selections can have different exit sets
\(D\). If a compatible selection satisfies the criterion successively
at every nonsingleton survivor set, induction yields a full stationary
Markov-perfect equilibrium. A certificate at only one stage guarantees
the two-active property at that stage; it does not impose it on any
already selected lower continuation.
