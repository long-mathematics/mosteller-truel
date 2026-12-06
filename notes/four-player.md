# Four players: existence and complete stationary equilibrium computation

## 1. Model and results

There are four players with positive, pairwise distinct accuracies in $(0,1]$.
Shots are independent. The firing order is a fixed cycle, skipping eliminated
players. On a turn a player may pass or shoot a living opponent.
The utility is $1$ for being the sole survivor and $0$ for every other outcome,
including infinite coexistence. There is no discount, ammunition limit, or
automatic termination after consecutive passes.

Strategies are stationary behavioral strategies in the survivor set and next
shooter. Equilibrium is required from every physical state. The certificates
below rule out arbitrary unilateral behavioral deviations; they do not
classify history-dependent equilibrium profiles.

The results are:

1. **Existence.** Every selection of stationary equilibria in the four
   three-player subgames extends to a stationary four-player equilibrium.
2. **Complete constructive classification.** For fixed lower continuations,
   all four-player stationary mixed equilibria are described by 81 families
   of bounded polyhedra, depending on a single scalar $Q$. This includes target
   ties, multiple equilibria, and a perfect shooter.
3. **Exact computation.** For rational accuracies and fixed rational lower
   continuation parameters, a finite procedure projects those polyhedra to
   exact algebraic points and open intervals in $Q$, retaining all vertices
   of every fiber. Convex combinations in flow coordinates recover every
   equilibrium.
4. **Lower-subgame boundaries.** Indifferent truel continuations are explicit
   parameters. Their value arrays are affine line segments after a change
   of parameter. At most three of the four lower truels can be indifferent
   simultaneously.
5. **New behavior relative to three players.** An equilibrium may target the
   weakest opponent. There are open parameter regions with two pure
   equilibria and an additional genuinely mixed equilibrium.

This is a constructive classification by explicit linear systems, not a claim
that one accuracy-ranking rule chooses a unique equilibrium. Universal
existence of a *pure* stationary equilibrium is not asserted.

## 2. Recursive continuation values

There are

$$
\sum_{k=2}^4 k\binom4k=12+12+4=28
$$

nonterminal physical states. The twelve duel states are fixed by mutual
shooting. The twelve three-player states are fixed by selecting one of the
equilibria in the [stationary truel classification](stationary-truel.md).

Let $S$ be a three-player survivor set and let $V^S(s)$ be its four-coordinate
winning-probability vector when $s\in S$ shoots next, with zero in the
eliminated player's coordinate.

If $i$ successfully eliminates $j$ while all four are alive, write

$$
d^{ij}=V^{N\setminus\{j\}}\bigl(\operatorname{next}_{N\setminus\{j\}}(i)\bigr).
$$

The next shooter is the next surviving player after $i$ in the original
cycle. It need not be the original next player if that player was eliminated.
Every vector $d^{ij}$ is nonnegative and has coordinate sum $1$.

Selections are made once per survivor set. The same selected truel policy
must be used regardless of who caused entry to that survivor set.

### Indifferent truels are affine value segments

In an indifferent truel with ordered accuracies $\alpha<\beta<\gamma$, let
$x$ be the weakest player's firing probability. Set

$$
D_0=\beta+\gamma-\beta\gamma,\qquad
D_1=D_0+\alpha(1-\beta)(1-\gamma).
$$

For every initial turn and every player's coordinate, simultaneously,

$$
V(x)=(1-\eta)V(0)+\eta V(1),
\qquad
\eta=\frac{xD_1}{D_0+x(D_1-D_0)}.
$$

The inverse is

$$
x=\frac{\eta D_0}{D_1-\eta(D_1-D_0)}.
$$

Indeed, each cycle-value numerator is affine in $x$ and the common denominator
is $D_0+x(D_1-D_0)$. The displayed fractional-linear reparameterization gives
the same convex interpolation in every coordinate.

Thus each indifferent survivor set supplies a parameter $\eta\in[0,1]$.
The four-player exit vectors are affine in these lower-continuation
parameters. The complete equilibrium set is obtained by varying them and
applying the classification below. Selecting only the pure endpoints would
lose genuine complete mixed strategies.

## 3. Targets separate from firing probabilities

Define

$$
r_i=\max_{j\ne i}d_i^{ij},
\qquad
T_i=\{j\ne i:d_i^{ij}=r_i\}.
$$

If $i$ shoots $j$, its one-action value is

$$
p_i d_i^{ij}+(1-p_i)V_i^{i^+},
$$

where $i^+$ is the next player in the four-player cycle.
The miss continuation is independent of the target.

**Target theorem.** In every equilibrium, a player assigns positive shooting
probability only to targets in $T_i$. These sets depend on the lower
continuations, not on the four-alive strategy profile.

When every $T_i$ is a singleton, finding pure four-alive equilibria reduces
to sixteen shoot/pass profiles. The unrestricted enumeration has $4^4=256$
profiles. Target ties are retained, including mixtures between maximizing
targets.

## 4. Exact values and verification

Let $x_{ij}$ be the probability that $i$ shoots $j$ while all four are alive.
Put

$$
s_i=\sum_{j\ne i}x_{ij},\qquad
q_i=1-p_i s_i,\qquad
H_i=p_i\sum_{j\ne i}x_{ij}d^{ij}.
$$

For cyclic order $i\to j\to k\to \ell$, a non-all-pass profile has

$$
V^i=
\frac{H_i+q_iH_j+q_iq_jH_k+q_iq_jq_kH_\ell}
     {1-q_iq_jq_kq_\ell}.
$$

For all-four passing, the actual value is zero, as prescribed by the utility.
It is not a free solution of a singular Bellman system.

A candidate is an equilibrium exactly when, at every own-turn state,

$$
V_i^i\geq V_i^{i^+},
$$

and

$$
V_i^i\geq p_i d_i^{ij}+(1-p_i)V_i^{i^+}
\quad\hbox{for every }j\ne i.
$$

These inequalities use actual values and valid lower equilibrium
continuations. They are sufficient against arbitrary unilateral deviations:
candidate values along a deviating play form a bounded nonnegative
supermartingale. At singleton outcomes they equal the terminal payoff; on
infinite nonterminating play the actual payoff is zero and is bounded by
the nonnegative limiting value. Fatou's lemma gives the payoff bound.

An independent finite verifier checks all four complete pure four-alive
deviations per player. If an opponent is active, first elimination is forced
almost surely and the deviator controls just one pre-elimination physical
state. The best target is fixed and the shoot/pass value is fractional-linear
in its own firing probability, so a pure endpoint attains the optimum.
If all opponents pass, repeatedly choosing a best target attains $r_i$,
while passing forever gives zero. Lower-state deviations cannot improve on
the already verified continuation equilibria.

## 5. Complete classification by one-parameter polyhedra

Fix the lower continuations. Rotate the cycle, without changing its
orientation, to put a possible unique perfect shooter last. Write the
resulting order as $1,2,3,4$. If no player is perfect, any cyclic anchor works.
The first three accuracies are then strictly less than one.

### First-cycle elimination masses

Define

$$
P_i=\prod_{h<i}q_h,\qquad
u_{ij}=P_i p_i x_{ij},\qquad
u_i=\sum_{j\in T_i}u_{ij},
$$

and

$$
Q=\prod_{i=1}^4q_i.
$$

The mass $u_{ij}$ is the probability that the first hit in one reference
cycle is the shot $i\to j$, without conditioning on there being a hit.
The quantities satisfy

$$
P_i=1-\sum_{h<i}u_h,\qquad
\sum_i u_i=1-Q,
$$

and the linear capacity bounds

$$
u_{ij}\geq0,\qquad
u_i\leq p_i\left(1-\sum_{h<i}u_h\right).
$$

Their scalar parameter lies in

$$
\prod_i(1-p_i)\leq Q<1.
$$

Every $P_i$ used for recovery is positive, including at $Q=0$, because the
only possible perfect shooter was placed last.

Conversely, recover the behavioral strategy by

$$
x_{ij}=\frac{u_{ij}}{p_iP_i},
\qquad
\Pr(i\text{ passes})=1-\frac{u_i}{p_iP_i}.
$$

The capacity and conservation constraints make these valid distributions,
with cycle-failure probability exactly $Q$.

### Linear response conditions at fixed $Q$

For $i=1,2,3$, put

$$
K_i(Q,u)=
\sum_{h>i}\sum_{j\in T_h}u_{hj}(d_i^{hj}-r_i)
+Q\sum_{h<i}\sum_{j\in T_h}u_{hj}(d_i^{hj}-r_i).
$$

For the last player use

$$
K_4(Q,u)=
\sum_{h<4}\sum_{j\in T_h}u_{hj}(d_4^{hj}-r_4).
$$

The absence of a factor $Q$ in the last row is essential. It cancels for
$Q>0$ and must stay canceled at $Q=0$, or a perfect shooter's profitable
passing deviations could be lost.

Choose one of three labels independently for every player:

| Label | Firing constraint | Response constraint |
|---|---|---|
| P: always pass | $u_i=0$ | $K_i\geq0$ |
| F: always fire | $u_i=p_iP_i$ | $K_i\leq0$ |
| I: indifferent | $0\leq u_i\leq p_iP_i$ | $K_i=0$ |

The I family includes its pure endpoints. This deliberate overlap avoids
unnecessary strict inequalities and keeps every fixed-$Q$ fiber closed.

### Classification theorem

For the chosen lower continuations, the full set of stationary four-alive
equilibria is exactly the union of the feasible points in these

$$
3^4=81
$$

families, followed by the recovery formula for $x_{ij}$.

For fixed $Q$, every constraint is linear in the $u_{ij}$. The fibers are
bounded polyhedra, since the nonnegative masses sum to $1-Q$.
No non-all-pass profile is omitted, and every recovered profile is an
equilibrium. All-four passing is not an equilibrium, as follows also from
the positive successful-hit bounds in Section 7.

### Proof of the response conditions

Fix player $i$. Let $Q_i$ be the probability that its three opponents
complete their turns without elimination, and let $E_i$ be their weighted
exit payoff to $i$. Define

$$
G_i=E_i-r_i(1-Q_i).
$$

If $i$ uses only maximizing targets, its value immediately after its turn
satisfies

$$
r_i-V_i^{i^+}=-\frac{G_i}{1-Q}.
$$

Thus passing is optimal when $G_i\geq0$, full shooting when $G_i\leq0$,
and both when $G_i=0$.

For $i<4$, first-cycle expansion gives

$$
K_i=P_{i+1}G_i,
$$

where $P_{i+1}>0$. For $i=4$, it gives $K_4=G_4$ directly.
The signs therefore agree, including when the perfect last player makes
$Q=0$. The target theorem and exact verification in Section 4 complete
both directions. $\square$

From the reference initial turn, the value vector also has the simple form

$$
V^1=\frac{\sum_{i,j}u_{ij}d^{ij}}{1-Q}.
$$

## 6. Exact elimination of the scalar parameter

For rational accuracies and fixed rational lower-continuation parameters,
all coefficients in a flow system are rational and affine in $Q$.
The optional module [four_player_mixed.py](../four_player_mixed.py) obtains
the entire feasible parameter set, not a numerical sample of $Q$.

The finite procedure is:

1. Compute the generic rank of the equality matrix over $\mathbb Q(Q)$.
2. If the augmented rank is larger, every feasible $Q$ must annihilate a
   nonzero augmented minor. Isolate its real roots and solve those fibers.
3. Otherwise, select independent equality rows and enumerate the possible
   active inequality bases of vertices. Cramer's rule gives rational vertex
   functions of $Q$.
4. Partition the parameter range at real roots of basis determinants,
   equality-rank minors, and inequality-slack numerators.
5. On each open interval, an exact rational sample determines the constant
   feasibility signs of every candidate vertex. Solve every critical-point
   fiber afresh, so rank drops and additional vertices are retained.

A bounded nonempty polyhedron is the convex hull of its vertices. Therefore
the returned point and interval cells, together with every flow vertex and
arbitrary convex weights, describe the whole equilibrium set. Convex mixing
is performed in flow coordinates; recovery to strategies is nonlinear.

Critical algebraic fibers use exact number-field arithmetic and certified
rational isolating intervals for sign decisions. No floating tolerance
decides feasibility. Different status cells may overlap and are not counts
of distinct equilibria.

When lower truels are indifferent, their $\eta$ parameters remain explicit.
The mathematical classification takes the union over those parameters.
The current optional program projects $Q$ for a *fixed rational selection*;
it does not jointly eliminate all lower-continuation parameters.

## 7. Existence for every lower-continuation selection

### Theorem

For any positive, pairwise distinct four accuracies and any fixed selection
of stationary truel equilibria, at least one stationary four-player
equilibrium exists. It is verified against arbitrary unilateral deviations.

The proof needs a strict inequality specific to the endogenous truel
continuations. Relabel by rank:

$$
0<a<b<c<d\leq1.
$$

Define

$$
L(x)=
\frac{x^2(1-a)^2(1-b)}
{(a+x-ax)\,[1-(1-a)(1-b)(1-x)]}.
$$

The successful-hit maxima satisfy

$$
r_A\geq\frac{a}{a+c-ac},\qquad
r_B\geq\frac{b}{b+d-bd},\qquad
r_C\geq L(c),\qquad r_D\geq L(d).
$$

To see the first two bounds, $A$ can eliminate $D$ and $B$ can eliminate
$A$. Each becomes the weakest survivor. In the resulting truel it can wait
until the two stronger players eliminate one another, then fire first in
a duel against an opponent of accuracy at most $c$ or $d$, respectively.
Equilibrium continuation values are at least these deviation guarantees.

For the third bound, let $C$ eliminate $D$; for the fourth, let $D$ eliminate
$C$. The surviving strongest player has accuracy $x=c$ or $d$ and faces
$a,b$. Both smaller players target it whenever they fire. Treating both as
always shooting gives the worst continuation. Starting immediately after
the strongest player's turn, surviving those two shots has probability
$(1-a)(1-b)$; its own hit has probability $x$; and a hit leaves a duel value
$x(1-a)/(a+x-ax)$. Summing repeated missed cycles gives exactly $L(x)$.
This bound is independent of cyclic orientation and the weakest player's
selected truel mixture.

### Exact positivity lemma

For $0<a<b<c<d\leq1$,

$$
F:=\frac{a}{a+c-ac}+\frac{b}{b+d-bd}+L(c)+L(d)>1.
$$

Here is a finite exact algebraic certificate. Put

$$
t=\frac{a}{1-a},\qquad u=\frac{b}{1-b},\qquad v=t+u+tu.
$$

Then

$$
L(x)=\frac{x^2}{(t+x)(v+x)}
$$

and

$$
F-1=
\frac{u}{u+d}
+\frac{d^2}{(t+d)(v+d)}
-\frac{vc}{(t+c)(v+c)}.
$$

Clear the positive denominator

$$
(u+d)(t+d)(v+d)(t+c)(v+c).
$$

The numerator is

$$
N=
u(t+d)(v+d)(t+c)(v+c)
+d^2(u+d)(t+c)(v+c)
-vc(u+d)(t+d)(v+d).
$$

Substitute $u=t+z$ and $d=c+w$. Then $t>0$, $z,w>0$, and $0<c<1$.
Expand $N$ in monomials in $t,z,w$, with coefficient polynomials in $c$.
There are 63 such coefficient polynomials, all of degree at most five.
Every coefficient has a representation

$$
P(c)=\sum_{h=0}^5 B_h\binom5h c^h(1-c)^{5-h},
\qquad B_h\geq0.
$$

The coefficient of $t^7$ is exactly $1$. Hence $N\geq t^7>0$.

The standard-library certificate
[four_player_existence.py](../certificates/four_player_existence.py)
constructs $N$ from the factored identity, checks all 378 Bernstein
coefficients using exact rational arithmetic, and independently reconstructs
every power-basis coefficient. This is an exact positivity certificate, not
a numerical parameter search. It also covers $d=1$ without a limit argument.

Consequently,

$$
\boxed{\sum_{i=1}^4 r_i>1.}
$$

### Perturbation and compactness proof of existence

For $0<\varepsilon<1$, constrain each player to fire with total probability
at least $\varepsilon$ in the four-player state. Every such profile reaches
a first elimination almost surely. Own-turn payoff is a continuous
linear-fractional function of the player's action row, with positive
denominator, and is quasiconcave in that row. Best-response sets are
nonempty, compact, convex, and upper hemicontinuous. Kakutani's fixed-point
theorem gives a stationary equilibrium of the constrained game.

Own-turn best responses suffice here for every initial turn: before first
elimination, each player controls only its own four-alive turn state.
Starting elsewhere, the prefix before first reaching that state or a lower
subgame is independent of its four-alive policy.

All positive target weights use $T_i$. Let $\varepsilon$ decrease to zero
and take a convergent subsequence of these profiles.

The limit cannot be all-four passing. If it were, eventually every firing
probability would be below one. Such a constrained best response has
$G_i\geq0$ in the sign convention of Section 5, and therefore

$$
V_i^i\geq r_i.
$$

The recurrence

$$
V^i=p_i\sum_jx_{ij}d^{ij}+q_iV^{i^+}
$$

gives $|V_k^i-V_k^{i^+}|\leq p_i s_i$ for every coordinate $k$.
As all firing probabilities tend to zero, the turn-state value vectors
therefore have the same subsequential limit $v$. Each prelimit profile
absorbs in a singleton, so $\sum_i v_i=1$. The displayed inequalities would
give $v_i\geq r_i$ for every $i$, contradicting $\sum_i r_i>1$.

The limit is consequently proper: $Q<1$. If its firing probability is
positive, it is eventually above the imposed lower bound, so the limiting
response has $G_i\leq0$. If it is below one, its limiting response has
$G_i\geq0$. These are exactly the unrestricted pass/full/indifference
conditions. Target support remains in $T_i$.

The resulting actual values satisfy all action inequalities. The
supermartingale/Fatou argument verifies the equilibrium even against
deviations that themselves create nontermination. $\square$

The same argument can fix an arbitrary single target from each $T_i$ before
applying Kakutani. Thus target randomization is not required for the
existence of at least one equilibrium. Shoot/pass randomization is retained.
This does not establish universal existence of a fully pure equilibrium.

## 8. Exact examples

### 8.1 Targeting the weakest: uniqueness among all stationary profiles

Take cycle $A\to B\to C\to D$ and

$$
(p_A,p_B,p_C,p_D)=(1/4,1/2,3/4,1).
$$

Every lower truel has a unique equilibrium: its weakest player passes and
its two stronger players shoot each other. The successful shooter's values
are:

| Shooter | Eliminate A | Eliminate B | Eliminate C | Eliminate D |
|---|---:|---:|---:|---:|
| A | — | $61/208$ | $13/40$ | $164/455$ |
| B | $31/56$ | — | $0$ | $3/35$ |
| C | $0$ | $0$ | — | $27/91$ |
| D | $1/8$ | $3/16$ | $3/8$ | — |

The unique stationary equilibrium, including mixed candidates, is

$$
A\to D,\qquad B\to A,\qquad C\to D,\qquad D\to C,
$$

with everyone always shooting. Exact projection of all 81 families yields
one point, $Q=0$, and one flow vertex.

Player $B$ eliminates the weakest player $A$ to become the weakest survivor.
Its successful-hit value is

$$
\frac34\frac47+\frac14\frac12=\frac{31}{56}.
$$

From $A$'s initial turn, the winning vector is

$$
\left(
\frac{25853}{116480},
\frac{117}{280},
\frac{405}{1456},
\frac{21}{256}
\right).
$$

### 8.2 An open region with two pure equilibria and one mixed equilibrium

Take cycle $A\to B\to C\to D$ and

$$
(p_A,p_B,p_C,p_D)=(4/5,3/4,7/10,9/10).
$$

All lower continuations and all maximizing targets are unique. The targets
are

$$
A\to D,\qquad B\to C,\qquad C\to D,\qquad D\to A.
$$

Players $B,C$ always shoot. Let $x,y$ be the firing probabilities of $A,D$.
Exactly three equilibria occur:

$$
(x,y)=(0,0),\qquad (1,1),\qquad
\left(\frac{15185}{19988},\frac{290}{1323}\right).
$$

For a direct completeness proof, $B$'s successful-hit value
$9330/12103$ exceeds its continuation value after any other player's
maximizing hit, namely $135/703$, $27/703$, and $90/481$.
If another player is active, the cyclic decision lemma therefore forces
$B$ to shoot. If $B$ alone were active, its unique victim $C$ would have
a positive-payoff deviation. All-pass is also impossible.

Given that $B$ shoots, $C$'s shoot-minus-wait numerator is multiaffine in
$(x,y)$, and its four corner values are

$$
\frac{18501}{33041},\quad
\frac{17493}{165205},\quad
\frac{22554483}{416647010},\quad
\frac{18182283}{2083235050}.
$$

All are positive, so $C$ always shoots. The remaining shoot-minus-wait
numerators are

$$
\frac{3(1323y-290)}{1093925}
\quad\hbox{for }A,\qquad
\frac{81(19988x-15185)}{12357800}
\quad\hbox{for }D.
$$

Their threshold responses give precisely the three points above.
At the mixed equilibrium, $Q=118/4997$.

The target inequalities, the forced actions of $B,C$, and the interior
locations of both thresholds are strict. Therefore the same three-equilibrium
structure persists in an open neighborhood of this accuracy vector.
Stationary mixing is not confined to lower-dimensional accuracy boundaries.

### 8.3 A target-mixture segment

For cycle $ABCD$ and

$$
p=(2/5,9/10,1/5,1/4),
$$

the entire stationary equilibrium family has $A\to B$, $C\to B$, and
$D\to C$, all with probability one. Player $B$ always shoots and uses any
mixture between targets $A,D$. Both successful-hit values are
$486/1081$.

Exact projection returns the point $Q=9/250$ with a two-vertex flow segment.
Its convex combinations recover the whole target-mixture family, rather
than just its two pure endpoints.

## 9. At most three indifferent lower truels

For ordered triple accuracies $a<b<c$, the weakest player's indifference
condition is $N_+(a,b,c)=0$ for the ascending cycle and $N_-(a,b,c)=0$ for
the reverse cycle, where

$$
N_+=(1-a)c^2(1-b)^2-bc-ab^2(1-c),
$$

$$
N_-=(1-a)c^2(1-b)-bc-b^2(1-c)[c+a(1-c)].
$$

Each polynomial strictly decreases with the weakest and middle accuracies.
For fixed weakest and middle accuracies, it is an upward quadratic in the
strongest accuracy with negative constant term, so it has one positive zero.

For four ranked players $A<B<C<D$, the six cyclic orientations, anchored
at $A$, induce the following signs on $(ABC,ABD,ACD,BCD)$:

| Four-player cycle | Truel orientations |
|---|---|
| ABCD | $++++$ |
| ABDC | $++--$ |
| ACBD | $-++-$ |
| ACDB | $--++$ |
| ADBC | $+--+$ |
| ADCB | $----$ |

If $ABD$ and $ACD$ have the same orientation, their common weakest and
strongest accuracies and different middle accuracies prevent both from
being indifferent. If they have different orientations, the table shows
that $ABC$ and $ABD$ have the same orientation; their different strongest
accuracies prevent both from being indifferent. Hence all four cannot be
indifferent simultaneously.

Consequently all complete pure equilibria can be enumerated by at most
$2^3=8$ lower pure selections, followed by at most 256 full-state profiles
per selection. Away from every lower indifference boundary, there is just
one lower selection.

## 10. Software, reproduction, and scope

The standard-library module [four_player.py](../four_player.py) provides:

- exact lower-continuation families and explicit mixed selections;
- successful-hit values and every maximizing target;
- actual value evaluation and two independent equilibrium certificates;
- all complete pure equilibria, including lower-state choices;
- flow encoding, recovery, and all 81 rational parametric systems.

The optional [four_player_mixed.py](../four_player_mixed.py) uses SymPy for
exact scalar projection and algebraic critical fibers. Install its pinned
dependency from [requirements-optional.txt](../requirements-optional.txt).

~~~bash
python four_player.py 1/4 1/2 3/4 1
python four_player.py 4/5 3/4 7/10 9/10 --mix A=15185/19988,D=290/1323
python certificates/four_player_existence.py
python -m unittest discover -s tests -v
~~~

To obtain the complete mixed set for a fixed continuation selection:

~~~python
import four_player
from four_player_mixed import equilibrium_cells

game = four_player.build_game(("4/5", "3/4", "7/10", "9/10"))
cells = equilibrium_cells(game)
for cell in cells:
    print(cell.lower, cell.upper, cell.vertices)
    print(cell.profile())  # these example cells are points with one vertex
~~~

For an interval cell, supply a concrete $Q$ strictly inside it. For a cell
with several vertices, supply arbitrary nonnegative convex weights summing
to one to recover every point in the flow fiber.

The tests include independent linear-system evaluation, complete pure
deviations, mixed and target-tied examples, exact parameter projection,
rank-drop fibers, irrational critical points, perfect-accuracy corrections,
and the positivity certificate.

The theoretical classification covers distinct positive real accuracies.
The production core uses exact rational input; the optional projection
supports exact algebraic outputs for fixed rational lower selections.
Tied and zero accuracies, arbitrary survivor utilities for four players,
and history-dependent equilibrium classification remain outside this stage.
The results do not assert universal pure-equilibrium existence or a universal
bound of two partially firing players.

## 11. Literature context

S. Mastrakoulis and A. Kehagias, *Static Nuel Games with Terminal Payoff*
(2025 chapter; [2024 preprint](https://arxiv.org/abs/2409.01681)), studies fixed
cyclic order with abstention forbidden. It proves stationary existence
and gives computational examples, including four-player targeting of a
weakest opponent. Its conclusion lists the abstention-allowed variant as
further work.

The weakest-target phenomenon itself is therefore not claimed as new here.
The present development keeps abstention available, uses the repository's
solved truel continuations, and supplies an exact mixed-equilibrium
classification and a separate existence proof for the stated four-player
model. No complete literature-priority claim is made.

The [dated literature audit](literature-review.md) gives Proposition 4.2
and Algorithm 3 as the mandatory-shooting theorem locators, and Section
5.2 as the source of the four-player examples. It also records earlier
n-uel sources and the full-text gaps that remain before claiming a new
passing-game existence or classification theorem.
