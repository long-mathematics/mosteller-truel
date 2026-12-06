# Coexistence utility: complete stationary classification

The distinction between survival and sole victory, and the universal-passing
observation under survival preferences, are established in Knuth's
*The Triel: A New Solution* (1973), reprinted with a 2011 addendum in
[*Selected Papers on Fun and Games*](https://www-cs-faculty.stanford.edu/~knuth/fg.html),
pp. 209–218. This note classifies the explicitly stated parameter family;
the [literature review](literature-review.md) separates that task from the
earlier conceptual observations.

## 1. Model, utility, and scope

Three players have known, pairwise distinct accuracies in $(0,1]$. Shots are
independent. The firing order is a fixed cycle, with eliminated players skipped.
A player may pass or shoot either living opponent. There is no discount,
ammunition limit, or automatic termination after consecutive passes.

The decreasing survivor set eventually stabilizes at a nonempty set
$S_\infty$, even when play continues forever. For a common parameter
$0\leq\lambda\leq1$, set

$$
u_i^\lambda(S_\infty)=
\begin{cases}
1,&S_\infty=\{i\},\\
\lambda,&i\in S_\infty,\ |S_\infty|\geq2,\\
0,&i\notin S_\infty.
\end{cases}
$$

Thus the expected utility is

$$
(1-\lambda)\Pr(S_\infty=\{i\})
+\lambda\Pr(i\in S_\infty).
$$

The endpoints are sole-survivor utility at $\lambda=0$ and survival-only utility
at $\lambda=1$. These are outcome utilities, not rewards accumulated per turn.

Strategies are stationary behavioral strategies in the physical state:
survivor set and next shooter. Every visit to a state uses its prescribed
action distribution. We require equilibrium from every physical state.
The classification covers all such mixed strategies, and its verification
allows arbitrary unilateral behavioral deviations. It does not classify
equilibria whose prescriptions depend on the preceding history.

Write $L,M,H$ for accuracy ranks, with

$$
0<a<b<c\leq1,
\qquad
D_{xy}=x+y-xy.
$$

The exhaustive family descriptions below assume this strict ranking.
The accompanying exact evaluator and pure enumerator also accept tied positive
accuracies; that broader computational scope is not an assertion that the
displayed mixed-family classification extends to ties.

## 2. All duel continuations

### Duel theorem

For positive accuracies $p_i,p_k$:

- If $0\leq\lambda<1$, the unique stationary equilibrium is mutual full shooting.
- If $\lambda=1$, the stationary equilibria are exactly mutual full shooting
  and mutual passing.

This includes stationary randomization: there are no additional partially
shooting stationary equilibria.

**Proof.** If both players pass, each gets $\lambda$. For $\lambda<1$, either
can shoot repeatedly against its passing opponent and obtain sole survival
almost surely, with utility $1>\lambda$. At $\lambda=1$, mutual passing already
gives each player its maximum possible utility.

If exactly one player shoots with positive probability, the passive player is
eventually killed and gets zero. From its own-turn state, taking a shot gives
a positive probability of sole survival and is a profitable deviation.

If both shoot with positive probabilities, a nondeviating opponent forces
termination almost surely under every unilateral deviation. Coexistence utility
therefore drops out of the comparison. The
[duel theorem for sole-survivor utility](duel.md) makes full shooting the unique
best response from one's own-turn state. This also verifies the resulting
mutual-shooting profile against arbitrary unilateral deviations. $\square$

When both shoot, the survival probability of $i$ when $k$ shoots next is

$$
w_i(k)=\frac{p_i(1-p_k)}{p_i+p_k-p_ip_k}.
$$

It is strictly below $1$ for every $p_k>0$. For fixed $p_i>0$ it decreases
strictly with $p_k$, since

$$
\frac{\partial w_i(k)}{\partial p_k}
=-\frac{p_i}{(p_i+p_k-p_ip_k)^2}.
$$

At $\lambda=1$, call a pair **peaceful** when its duel prescription is mutual
passing, and **fighting** when it is mutual shooting. Each of the three pairs
must select one of these two equilibria. There are eight selections.

## 3. Complete theorem for $0\leq\lambda<1$

### Theorem 1: the coexistence threshold

For distinct positive accuracies, all stationary equilibria are:

1. Every stationary equilibrium of the sole-survivor model, with exactly the
   same strategies and values.
2. In addition, all three passing while all three are alive, with mutual
   shooting in every duel, if and only if

$$
\lambda\geq\lambda_*,
\qquad
\boxed{\lambda_*=\frac{c(1-a)}{a+c-ac}.}
$$

There are no other stationary mixed equilibria. In particular, the threshold
does not create a continuum interpolating between peaceful and fighting play.
Any weakest-player indifference mixtures from the sole-survivor classification
remain available.

The threshold is independent of the middle accuracy, the initial shooter,
and the cyclic orientation.

### Proof

The duel theorem fixes every pair continuation as mutual shooting. Call a
player **active** if it shoots with positive probability while all three are
alive.

**No active players.** Fix a deviator $i$ against two opponents who keep
passing in the three-player state. The deviator cannot die before it causes
the first elimination. If it never causes an elimination, its utility is
$\lambda$. If it first eliminates one opponent and leaves $k$, then $k$ shoots
next in the duel, and its optimal conditional utility is $w_i(k)$.

Every deviation is therefore bounded by

$$
\max\{\lambda,\max_{k\ne i}w_i(k)\}.
$$

This bound is attained by passing forever or repeatedly shooting a fixed
target until success and then playing the duel optimally. All-three passing
is consequently an equilibrium precisely when

$$
\lambda\geq w_i(k)\quad\hbox{for all }i\ne k.
$$

For $f(x,y)=x(1-y)/(x+y-xy)$,

$$
\frac{\partial f}{\partial x}
=\frac{y(1-y)}{(x+y-xy)^2}\geq0,
\qquad
\frac{\partial f}{\partial y}
=-\frac{x}{(x+y-xy)^2}<0.
$$

The maximum over available ordered pairs is $f(c,a)=\lambda_*$.
This tests a complete deviation that may keep shooting until it hits, rather
than only a single attempted shot.

**Exactly one active player.** Its positive stationary firing probability
forces an eventual elimination. Conditional on firing, the miss continuation
is the same for both targets, while the successful-hit value strictly favors
leaving the less accurate opponent. Thus it must target its stronger opponent
exclusively. That target is eventually eliminated and receives zero.

From the target's own-turn state, a shot at its own stronger opponent leaves
the weaker opponent on a hit and gives positive continuation value. The
weaker of its two opponents has accuracy less than $1$, even if $c=1$.
A one-shot deviation followed by the prescribed continuation therefore
improves on zero. Exactly one active player is impossible.

**At least two active players.** Under any unilateral deviation, at least one
nondeviating active player remains. Its positive elimination probability on
each turn forces the first elimination almost surely. The ensuing duel also
terminates almost surely under any unilateral deviation, since a surviving
nondeviating opponent always shoots.

Thus the final survivor set is a singleton almost surely in every comparison
relevant to equilibrium verification. All utilities coincide with those of
the sole-survivor game. These profiles are equilibria exactly when they are
the already classified sole-survivor equilibria. $\square$

### Baseline rule recalled

The [sole-survivor classification](stationary-truel.md) fixes $H\to M$ and
$M\to H$, both with probability one. Set

$$
W=\frac{a(1-b)}{D_{ab}}.
$$

For cycle $L\to M\to H$, put

$$
R=\frac{a}{D_{bc}}
\left(\frac{b}{D_{ab}}+\frac{(1-b)c}{D_{ac}}\right);
$$

for cycle $L\to H\to M$, put

$$
R=\frac{a}{D_{bc}}
\left(\frac{c}{D_{ac}}+\frac{(1-c)b}{D_{ab}}\right).
$$

The weakest player passes if $W<R$, shoots $H$ if $W>R$, and uses any
shoot/pass mixture if $W=R$.

### Threshold boundary and player-specific corollary

At $\lambda=\lambda_*$, the strongest player is indifferent between peace and
its best attack against two passing opponents. Giving it positive stationary
firing probability would, however, create a one-active-player profile, whose
intended victim has a profitable response. The additional equilibrium is
all-three passing itself, not an interpolating family.

The same proof permits player-specific values $0\leq\lambda_i<1$.
The baseline equilibria persist, and all-three passing is added exactly when

$$
\lambda_i\geq \max_{k\ne i}w_i(k)\quad\hbox{for every }i.
$$

This corollary retains the assumption that each player assigns the same utility
to every coexistence outcome containing that player.

## 4. Endpoint preliminaries: $\lambda=1$

Fix one of the eight choices of peaceful and fighting duels.
All-three passing is always an equilibrium: every player receives its maximum
utility $1$, and every selected duel continuation is itself an equilibrium.

Conditional on $i$ eliminating $j$, leaving $k$, its continuation value is

$$
r_i(j)=
\begin{cases}
1,&\{i,k\}\text{ is peaceful},\\
w_i(k),&\{i,k\}\text{ is fighting}.
\end{cases}
$$

Every positive shooting weight must maximize this successful-hit value,
because the continuation after a miss is independent of the target.
Consequently:

- A player belonging to a peaceful pair fires only at targets whose
  elimination leaves a peaceful pair containing that player.
- A player belonging to no peaceful pair fires only at its stronger opponent.

### Lemma: exactly one active player is impossible

Suppose only $i$ is active. It eventually causes an elimination almost surely,
but can instead pass forever and receive $1$. Hence every target it uses
would have to give successful-hit continuation value $1$.

If it uses just one target $j$, then $j$ is certain to die and gets zero.
An appropriate shot from $j$'s own-turn state gives a positive survival
probability: leave a peaceful partner if one is available, or leave its
less accurate opponent for a fighting duel. Strict ranking ensures that the
latter opponent has accuracy below $1$.

If it uses both targets with positive probability, both pairs containing $i$
are peaceful. Each other player has survival probability strictly below $1$,
but can shoot the third player and obtain value $1$ on a hit by entering a
peaceful duel with $i$. A one-shot deviation strictly improves its payoff.
Explicitly, if $V_j<1$ is a passive player's current survival value, passing
makes it equal to the unchanged next-turn continuation. The one-shot gain
is therefore $p_j(1-V_j)>0$.
Either case contradicts equilibrium. $\square$

### Lemma: valid local verification after a forced first elimination

For any stationary candidate with at least two active players, a unilateral
deviation leaves a nondeviating active player who forces the first elimination
almost surely. Suppose also that every selected duel continuation is an
equilibrium.

It is therefore valid to compare actions against their actual continuation
values and stop at the first elimination. More formally, candidate values
along a deviating play are a bounded supermartingale until that almost-surely
finite stopping time when every action inequality holds. Bounded convergence
gives the value bound at the exit, and duel optimality bounds every subsequent
deviation.

This argument does not assert a one-step deviation principle for arbitrary
undiscounted games with positive infinite-play payoffs.

## 5. Complete endpoint classification

In every case below, all-three passing must be added. A description of an
arbitrary action distribution includes its pure endpoints. Families may
overlap. Labels in each case are defined locally and need not be accuracy
ranks unless explicitly stated.

### Theorem 2A: no peaceful pairs

The non-all-pass equilibria are exactly the sole-survivor equilibria recalled
in Section 3. This gives the baseline family plus all-three passing.

**Proof.** One active player cannot be an equilibrium. With at least two,
singleton absorption occurs almost surely under every unilateral deviation,
so the survival and sole-survivor comparisons agree. $\square$

### Theorem 2B: exactly one peaceful pair

Let the peaceful pair be $\{U,V\}$, with $p_U<p_V$, and let $Z$ be the
remaining player.

Normally there is one non-all-pass equilibrium:

$$
U\to Z,\qquad V\to Z,\qquad Z\to V,
$$

with all three always shooting.

There is one exception. If $p_V=1$ and the cycle is $U\to V\to Z$, then
$V$ always shoots $Z$, $Z$ always shoots $V$, and $U$ uses any mixture of
passing and shooting $Z$.

**Proof.** Players $U,V$ each obtain successful-hit value $1$ by eliminating
$Z$, strictly more than by eliminating the other peaceful partner. Player
$Z$ has no peaceful continuation and prefers leaving $U$, so it targets $V$.

In any non-all-pass equilibrium, $Z$ must be active: otherwise the active
peaceful endpoints eventually kill it, while its own successful shot would
give positive continuation value. At least one peaceful endpoint is active,
since one active player is impossible. Permanently passing then gives $Z$
zero, while its successful hit has positive value. The cyclic decision
lemma forces $Z$ to shoot with probability one.

Player $V$ also shoots with probability one. Passing allows $Z$ a positive
chance to act and kill it; any intervening shot by $U$ can miss because
$p_U<1$. A successful shot by $V$ guarantees its own survival.

For $U$, a hit on $Z$ likewise guarantees survival. If $Z$ can act before
the first elimination, it can kill $V$, leaving a fighting $UZ$ duel in
which $U$ has survival probability

$$
\frac{p_U}{p_U+p_Z-p_Up_Z}<1.
$$

The only way that risk disappears immediately after $U$ passes is for
$V$ to act next and kill $Z$ with certainty. This is exactly the stated
perfect-accuracy exception. The action comparisons and the forced-exit
lemma verify all the prescribed mixtures. $\square$

### Theorem 2C: exactly two peaceful pairs

The peaceful-pair graph is a path. Let $X$ be its center and label the
leaves so that the cycle is $X\to Y\to Z$. Thus $XY$ and $XZ$ are peaceful,
while $YZ$ is fighting.

The main family is:

$$
Y\to Z\text{ always},\qquad Z\to Y\text{ always},
$$

with $X$ using any distribution over passing, shooting $Y$, and shooting $Z$.

If $p_X=1$, there is also the family:

$$
X\to Y\text{ always},\qquad Y\to Z\text{ always},
$$

with $Z$ using any mixture of passing and shooting $Y$.

These families and all-three passing are exhaustive.

### Theorem 2D: all three pairs peaceful

The non-all-pass equilibria are the union of the following families.

1. **Everyone shoots.** Each player always shoots, with any distribution
   between its two targets.
2. **An untargeted player.** Choose $I$. The other two always shoot each
   other, and $I$ uses any distribution over passing and its two targets.
3. **A perfect next shooter.** If the cycle is $I\to H\to K$ and $p_H=1$,
   then $H$ always shoots $K$, $K$ always shoots with any distribution
   between targets $I,H$, and $I$ uses any distribution over passing and
   its two targets.

The third family explains how $I$ can pass even if $K$ sometimes targets it:
from $I$'s turn, $H$ eliminates $K$ before $K$ can act. This is a consequence
of the current cyclic order, not remembered aggression or a punishment rule.

## 6. Proof of Theorems 2C and 2D

Write

$$
x_{ij}=\Pr(i\text{ shoots }j),\qquad
s_i=\sum_{j\ne i}x_{ij},\qquad
h_{ij}=p_i x_{ij},\qquad
q_i=1-p_i s_i.
$$

With two or three peaceful pairs, every player has an available
successful-shot value $1$. The target rule therefore forces every positive
shooting weight to leave a peaceful pair on a hit.

For a non-all-pass profile, put

$$
\Delta=1-q_iq_jq_k>0.
$$

For cyclic order $i\to j\to k$, the probability that $i$ is the first victim,
starting at $j$, is

$$
\frac{h_{ji}+q_jh_{ki}}{\Delta}.
$$

Every permitted first elimination leaves a peaceful duel, so $i$'s actual
survival value after passing is

$$
V_i^j=1-\frac{h_{ji}+q_jh_{ki}}{\Delta}.
$$

Passing gives $V_i^j$ and a permitted aimed shot gives
$p_i+(1-p_i)V_i^j$. Therefore a player can assign positive probability to
passing only when $V_i^j=1$.

We obtain the following equivalent exact criterion:

1. Every positive shooting weight leaves a peaceful pair.
2. For every cyclic triple $i\to j\to k$,

$$
\boxed{(1-s_i)(h_{ji}+q_jh_{ki})=0.}
$$

All-three passing also satisfies these conditions. For non-all-pass profiles,
the criterion excludes a single active player and is sufficient by the
forced-exit lemma.

### At most one player can shoot with probability below one

Suppose $s_i<1$ and $s_j<1$, with cycle $i\to j\to k$. Then $q_i,q_j>0$.
The condition for $i$ gives $h_{ji}=h_{ki}=0$. The condition for $j$ gives
$h_{kj}=0$, so $k$ has no positive shooting probability and $q_k=1$.
Returning to $j$'s condition gives $h_{ij}=0$. The condition for $k$ now gives
$h_{ik}+q_i h_{jk}=0$, so both remaining shooting weights also vanish.

Thus the whole profile is all-three passing. Every non-all-pass equilibrium
with two or three peaceful pairs has at most one player whose total firing
probability is below one.

### Three peaceful pairs

If everyone shoots with probability one, every target mixture satisfies the
criterion: this is Theorem 2D's first family.

Otherwise let $i$ be the unique player with $s_i<1$, and write the cycle as
$i\to j\to k$. Both opponents always shoot. The condition becomes

$$
h_{ji}+(1-p_j)h_{ki}=0.
$$

If $p_j<1$, neither opponent ever targets $i$, so they always shoot each
other. This gives the second family.

If $p_j=1$, player $j$ must always shoot $k$, while $k$ may choose either
target. This gives the third family. It includes the case in which $k$
never targets $i$ and the two families overlap.

### Two peaceful pairs

Use cycle $X\to Y\to Z$ from Theorem 2C. Write $a_X,b_X$ for $X$'s
probabilities of shooting $Y,Z$, and write $r,t$ for $Y,Z$'s firing
probabilities. Their only permitted targets are $Y\to Z$ and $Z\to Y$.

If $r<1$, the criterion for $Y$ forces $t=0$ and $a_X=0$.
Then the criterion for $Z$ forces $b_X=0$ and $r=0$.
Thus every non-all-pass profile has $r=1$.

If $t=1$, the center is unrestricted: this is the main family.
If $t<1$, its condition is

$$
b_X=0,\qquad 1-p_X(a_X+b_X)=0.
$$

It follows that $p_X=1$ and $a_X=1$, yielding exactly the additional family.
$\square$

## 7. Exact counts of pure stationary equilibria

Let $N_0$ be the number of pure sole-survivor equilibria for the specified
accuracies and cycle:

$$
N_0=1\text{ if }W\ne R,\qquad N_0=2\text{ if }W=R.
$$

Count complete profiles, including their prescriptions in all three duel
subgames, even when a duel is not reached from a particular initial state.

| Peaceful pairs | Pure profiles when $c<1$ | Additional profiles when $c=1$ |
|---|---:|---:|
| None | $N_0+1$ | $0$ |
| Exactly one, summed over its three choices | $6$ | $1$ |
| Exactly two, summed over its three choices | $12$ | $1$ |
| All three | $12$ | $1$ |

Therefore, at $\lambda=1$,

$$
\boxed{N_{\rm pure}=31+N_0+3\,\mathbf1_{\{c=1\}}.}
$$

There are 32 pure equilibria for imperfect accuracies away from the baseline
indifference boundary, and 33 on that boundary. With a perfect strongest
player the corresponding counts are 35 and 36.

For one peaceful pair, exactly one selection contains the perfect player
and its cyclic predecessor, producing the single additional pure profile.
For two peaceful pairs, only the selection with the perfect player as center
adds a profile. With all pairs peaceful, the perfect-next-shooter family
adds one pure profile beyond the other families.

These counts do not replace the mixed classification: the endpoint also
contains the explicitly parameterized continuous families in Theorem 2.

## 8. Mosteller's parameters and welfare

Take

$$
(p_A,p_B,p_C)=(3/10,1,1/2),
\qquad A\to B\to C.
$$

The baseline has $A$ passing, $B$ shooting $C$, and $C$ shooting $B$.
From $A$'s turn its payoff vector is $(3/10,7/10,0)$.

The threshold is

$$
\lambda_*=1-3/10=7/10.
$$

Below $7/10$ the baseline is the only stationary equilibrium. From $7/10$
up to, but excluding, $1$, all-three passing with shooting duels is also an
equilibrium and has payoff $(\lambda,\lambda,\lambda)$. At $7/10$ it weakly
Pareto-dominates the baseline, with strict improvement for $A,C$; above
$7/10$ it strictly improves every coordinate.

At $\lambda=1$ there are 35 pure stationary equilibria, as well as the
continuous mixed families. For a concrete perfect-accuracy exception, select
the peaceful duel $AB$ and fighting duels $AC,BC$. Then

$$
B\to C\text{ always},\qquad C\to B\text{ always},
$$

and $A$ uses any mixture of passing and shooting $C$. From $A$'s turn,
its payoff is $1$: either it eliminates $C$ or the next shooter $B$ does.
Both paths lead to the peaceful $AB$ continuation.

### Equilibrium and Pareto selection are different questions

At $\lambda=1$, all-three passing gives $(1,1,1)$ for every choice of duel
continuations. There are eight such complete stationary equilibrium profiles.
Every other stationary profile in the classification causes a first
elimination almost surely. Its survival-payoff sum is at most $2$, so
$(1,1,1)$ Pareto-dominates it from every initial turn state.

Thus the unique Pareto-undominated equilibrium payoff vector at the
three-player state is $(1,1,1)$. This does not select the off-path duel
prescriptions. If Pareto efficiency is additionally required from every
duel state, peaceful duels dominate fighting duels, and **universal passing
is the unique stationary equilibrium profile satisfying that stronger
selection requirement**.

For $\lambda<1$, existence of a peaceful equilibrium alone need not establish
its Pareto efficiency. One useful sufficient condition is $\lambda\geq1/3$:
the total utility of any final survivor set is at most $3\lambda$, so no
profile can Pareto-improve on $(\lambda,\lambda,\lambda)$.

### The endpoint is a genuine change

For every $\lambda<1$, all duel firing probabilities in equilibrium equal
one. Hence an endpoint equilibrium prescribing even one peaceful duel is
not the limit of equilibria as $\lambda$ increases to one in the space of
complete physical-state strategy profiles. The added families are caused
by the change in the duel equilibrium set.

## 9. Exact values and complete-deviation verification

The module [coexistence.py](../coexistence.py) evaluates stationary mixtures
using exact rational arithmetic and enumerates all pure equilibria, including
the endpoint's eight duel-continuation selections.

For an arbitrary selected stationary profile, let $d^{ij}$ be the vector
after $i$ successfully eliminates $j$, leaving $k$:

$$
d_j^{ij}=0.
$$

For a peaceful $ik$ continuation,

$$
d_i^{ij}=d_k^{ij}=\lambda.
$$

For a fighting continuation,

$$
d_i^{ij}=w_i(k),\qquad
d_k^{ij}=\frac{p_k}{p_i+p_k-p_ip_k}.
$$

The evaluator can compute a peaceful pair's prescribed payoff even below
$\lambda=1$, but the equilibrium verifier rejects that continuation there.

Set $H_i=p_i\sum_{j\ne i}x_{ij}d^{ij}$ and $q_i=1-p_i s_i$.
For a non-all-pass profile and cyclic order $i\to j\to k$,

$$
V^i=\frac{H_i+q_iH_j+q_iq_jH_k}{1-q_iq_jq_k}.
$$

For all-three passing, the actual value is $(\lambda,\lambda,\lambda)$
from every turn. It is not an arbitrary solution to a singular recurrence.

### Why three complete pure deviations per player suffice

This verification result applies to any positive accuracies, including ties,
provided the selected duel prescriptions are equilibria.

Fix player $i$'s stationary opponents. If at least one opponent is active,
first elimination is forced almost surely. Before that elimination, $i$
controls only one physical state: its turn with all three alive.

Let $r=\max_{j\ne i}r_i(j)$, let $Q<1$ be the probability that its opponents
complete their turns without elimination, and let $E$ be their weighted
exit payoff. Its own-turn Bellman map is

$$
v\longmapsto
\max\{E+Qv,\ p_ir+(1-p_i)(E+Qv)\}.
$$

This is a contraction with constant at most $Q<1$. Its optimal value is
attained by always passing or always shooting a fixed maximizing target.
The stopped-value argument verifies optimality against arbitrary unilateral
behavioral deviations.

If both opponents always pass, the best-response value is

$$
\max\{\lambda,r_i(j),r_i(k)\},
$$

again attained by one of the three complete pure policies. These policies
are tested from every turn state, with optimal selected duel continuations.
Thus the finite test is necessary and sufficient.

### A regression case for invalid local verification

With tied accuracies $(1,1,1)$, survival-only utility, and all fighting duels,
consider $A$ always shooting $B$ while $B,C$ pass with all three alive.
All one-action inequalities hold: $A,B$ have value zero and $C$ has value one.
Nevertheless, $A$ can pass forever and raise its payoff to one.

The complete-deviation verifier rejects this candidate. This example is
outside the strict-ranking classification but within the evaluator's
positive-accuracy scope.

## 10. Scope and literature

Theorems 1 and 2 completely resolve the common coexistence-utility family
for distinct positive accuracies, fixed cyclic order, and stationary
behavioral equilibria, including perfect accuracy and all mixed families.
They do not resolve zero accuracies, all mixed families on tied-accuracy
strata, arbitrary survivor-set utilities, or history-dependent equilibrium
classification.

Related literature includes:

- D. M. Kilgour, *The Sequential Truel*, International Journal of Game Theory
  4, 151–174 (1975), [DOI](https://doi.org/10.1007/BF01780632).
- D. M. Kilgour, *Equilibrium points of Infinite Sequential Truels*,
  International Journal of Game Theory 6, 167–180 (1977),
  [DOI](https://doi.org/10.1007/BF01774660). Its abstract describes preassigned
  duel values, so model assumptions must be compared before transferring a
  classification.
- A. Kehagias and S. Mastrakoulis, *Stationary and Nonstationary Equilibria of
  Duel and Truel with Random Shooting Order*, Journal of Optimization Theory
  and Applications 208, article 47 (2026),
  [DOI](https://doi.org/10.1007/s10957-025-02873-4), published online in 2025.
  Its random-order model also studies survivor-dependent payoffs and
  nonshooting equilibria; the firing-order convention differs from this note.

The proofs here are self-contained extensions of the repository's stated
baseline. No literature-priority or novelty claim is made.
