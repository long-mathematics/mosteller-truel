# The stationary truel with sole-survivor utility

## 1. Scope and conventions

There are three players with known positive accuracies, a fixed cyclic firing
order, and independent shot outcomes. A living player may target either living
opponent or deliberately pass. Eliminated players are skipped. There is no
discount, ammunition constraint, or automatic termination after passes.

The payoff to a player is 1 for being the sole survivor and 0 otherwise,
including infinite coexistence. We require equilibrium from every possible
turn state. Strategies are stationary in the physical state: the current
survivor set and next shooter. Stationary randomization is permitted in the
classification below, although the generic equilibrium is pure.

The [duel theorem](duel.md) fixes every two-player continuation: both players
shoot on every turn. The present note classifies all stationary equilibria for
three strictly unequal positive accuracies. It also gives an exact candidate
test for arbitrary positive accuracies, including ties.

The proofs are self-contained. No novelty claim is made. Classical background
includes D. M. Kilgour, "The Sequential Truel," International Journal of Game
Theory 4, 151–174 (1975), [DOI: 10.1007/BF01780632](https://doi.org/10.1007/BF01780632).
Toral and Amengual's
[*Distribution of winners in truel games* (2005)](https://arxiv.org/abs/cond-mat/0505388)
also recovers the baseline regimes using Markov chains. The
[literature review](literature-review.md) records these antecedents and the
remaining need to inspect Kilgour's detailed hypotheses and boundaries.

## 2. The best target, conditional on shooting

Suppose player $i$ eliminates $j$, leaving $k$ alive. Player $k$ moves next.
The duel continuation value to the successful shooter is

$$
w_i(k)=\frac{p_i(1-p_k)}{p_i+p_k-p_ip_k}.
$$

At an all-alive state with $i$ to move, write $V_i^{i^+}$ for $i$'s
continuation value when the turn advances without elimination. Passing gives
$V_i^{i^+}$. Targeting $j$ gives

$$
p_iw_i(k)+(1-p_i)V_i^{i^+}.
$$

The miss continuation is the same for both targets. Moreover, for fixed
$p_i>0$,

$$
\frac{\partial}{\partial p_k}w_i(k)
=-\frac{p_i}{(p_i+p_k-p_ip_k)^2}<0.
$$

**Target rule.** Conditional on firing while all three are alive, a player
targets the more accurate opponent, leaving the less accurate opponent for
the duel. The target is unique when the other two accuracies are unequal.
Equal-accuracy targets are payoff-equivalent for the acting player.

This rule does not decide whether firing is better than passing.

## 3. A cyclic decision lemma

Fix the other players' stationary strategies and suppose at least one of
them shoots with positive probability. Fix the acting player's preferred
target. Let:

- $r$ be the player's duel value conditional on its own successful shot;
- $Q<1$ be the probability that the other two players complete their turns
  without an elimination;
- $E$ be the expected continuation payoff contributed by an elimination during
  those turns, with zero contribution on the event of no elimination.

The payoff from passing on all future all-alive turns is

$$
R=\frac{E}{1-Q}.
$$

If the player's effective elimination probability on its own turn is $t$
between 0 and its accuracy, its value $F(t)$ from that turn satisfies

$$
F(t)=tr+(1-t)\bigl(E+QF(t)\bigr).
$$

Consequently

$$
F(t)=\frac{tr+(1-t)E}{1-(1-t)Q},
\qquad
F'(t)=
\frac{(1-Q)(r-R)}{[1-(1-t)Q]^2}.
$$

Thus:

- $r>R$ forces shooting on every turn;
- $r<R$ forces passing on every turn;
- $r=R$ makes every stationary shooting probability optimal.

This compares complete stationary policies. In particular, it does not
confuse passing once and then shooting with passing on every subsequent turn.

## 4. Complete classification for unequal accuracies

Relabel the players as $L,M,H$, with accuracies

$$
0<a<b<c\le 1.
$$

These labels indicate accuracy, not the order of play. Define

$$
D_{ab}=a+b-ab,\qquad
D_{ac}=a+c-ac,\qquad
D_{bc}=b+c-bc.
$$

There are two cyclic orientations, up to rotation:

$$
L\longrightarrow M\longrightarrow H\longrightarrow L
$$

and

$$
L\longrightarrow H\longrightarrow M\longrightarrow L.
$$

Changing who starts within a fixed cycle changes initial payoffs, but not the
stationary equilibrium prescriptions.

### Theorem

In every stationary Markov-perfect equilibrium:

1. $H$ shoots $M$ on every all-alive turn.
2. $M$ shoots $H$ on every all-alive turn.
3. $L$ either passes or shoots $H$, according to the comparison below.

Set

$$
W=\frac{a(1-b)}{D_{ab}}.
$$

This is $L$'s duel value conditional on successfully eliminating $H$.
It is not the unconditional value of taking one shot.

If the cycle is $L\to M\to H$, set

$$
R_{LMH}
=\frac{a}{D_{bc}}
\left(\frac{b}{D_{ab}}+
      \frac{(1-b)c}{D_{ac}}\right).
$$

If the cycle is $L\to H\to M$, set

$$
R_{LHM}
=\frac{a}{D_{bc}}
\left(\frac{c}{D_{ac}}+
      \frac{(1-c)b}{D_{ab}}\right).
$$

Use the $R$ corresponding to the actual cycle. The weakest player's action is:

| Comparison | Weakest player's equilibrium action |
|---|---|
| $W<R$ | Always pass |
| $W>R$ | Always shoot $H$ |
| $W=R$ | Any stationary mixture of passing and shooting $H$ |

There are no other stationary equilibria for strictly unequal positive
accuracies. In particular, no parameter region requires randomization:
at equality both pure endpoint profiles are equilibria as well.

### Proof that the two stronger players always shoot

The target rule implies that any shot by $L$ or $M$ targets $H$, and any shot
by $H$ targets $M$.

An equilibrium cannot have no active shooters: a player can shoot and obtain
a positive payoff. It cannot have exactly one active shooter either. That
shooter eventually eliminates its unique preferred target, whose current
payoff is zero. From the targeted player's own-turn state, a shot at its own
preferred target gives a strictly positive chance of a favorable duel and
therefore a profitable deviation. Positivity follows from $a<b<c\le1$, so
both $a$ and $b$ are less than 1.

The strongest player $H$ must be active. Otherwise at least one of the other
players eventually eliminates $H$, giving it payoff zero, while firing can
give it a positive payoff.

There is at least one other active shooter, and every shot by an opponent
targets $H$. Hence the payoff to $H$ from passing forever is zero, while its
own successful shot has positive continuation value

$$
\frac{c(1-a)}{D_{ac}}>0.
$$

The cyclic decision lemma therefore forces $H$ to shoot on every turn.

It remains to establish the same conclusion for $M$.

If $L$ never shoots, passing forever gives $M$ payoff zero because $H$
continues targeting it. Its own successful shot gives

$$
r_M=\frac{b(1-a)}{D_{ab}}>0.
$$

Thus $M$ shoots on every turn.

Suppose instead that $L$ shoots with positive probability. When another player
causes the first elimination, $L$ receives either

$$
u=\frac{a}{D_{ab}}
\quad\text{if $M$ eliminates $H$,}
$$

or

$$
v=\frac{a}{D_{ac}}
\quad\text{if $H$ eliminates $M$.}
$$

Here $u>v$. The payoff to $L$ from passing forever is therefore at least $v$.
Since positive shooting probability is optimal for $L$, the cyclic decision
lemma requires $W\ge v$. Rearrangement gives

$$
c\ge\frac{b}{(1-a)(1-b)}.
\tag{1}
$$

Now let $M$ pass forever. It wins only if $L$ eliminates $H$ first, followed
by $M$ winning the resulting duel in which $M$ shoots first. The latter
probability is $b/D_{ab}$. The probability of the former event is at most
$a/D_{ac}$: this upper bound gives $L$ the first turn against $H$ and lets
$L$ shoot on every turn. It remains an upper bound for either original
cyclic order and every stationary shooting probability of $L$.

Hence $M$'s full-pass value satisfies

$$
R_M\le\frac{b}{D_{ab}}\frac{a}{D_{ac}}.
$$

Condition (1), together with $b>a$, implies

$$
c(1-a)^2
\ge\frac{b(1-a)}{1-b}
>a>a^2.
$$

Equivalently, $a/D_{ac}<1-a$. Therefore

$$
R_M<
\frac{b(1-a)}{D_{ab}}
=r_M.
$$

The cyclic decision lemma forces $M$ to shoot on every turn. This proves the
first two assertions even when stationary randomization is allowed.

### Proof of the weakest player's rule

With $M$ and $H$ shooting at each other, let $L$ pass until one of them is
eliminated. If $M$ shoots first among the two, the first cycle contributes

$$
b\frac{a}{D_{ab}}+
(1-b)c\frac{a}{D_{ac}},
$$

and the probability of repeating the cycle is $(1-b)(1-c)$. Dividing by
$D_{bc}$ gives $R_{LMH}$.

If $H$ shoots first, the corresponding contribution is

$$
c\frac{a}{D_{ac}}+
(1-c)b\frac{a}{D_{ab}},
$$

giving $R_{LHM}$. Applying the cyclic decision lemma with successful-shot
continuation $W$ gives the stated comparison.

Conversely, each prescribed weak-player policy satisfies its best-response
condition. The target rule excludes inferior targets. The preceding argument
shows that $M$ and $H$ are strict shooting best responses whenever $L$ shoots
optimally; if $L$ passes, their shooting incentives are immediate.
The actual-value verification in Section 7 then proves equilibrium against
complete unilateral deviations. This proves both existence and completeness
of the classification. $\square$

## 5. Polynomial tests and firing-order comparison

The comparison can be made without subtracting rational expressions. Define

$$
N_{LMH}
=c\bigl[c(1-b)^2-b\bigr]
-a\bigl[c^2(1-b)^2+b^2(1-c)\bigr],
$$

$$
N_{LHM}
=c\bigl[c(1-b)-b-b^2(1-c)\bigr]
-a\bigl[c^2(1-b)+b^2(1-c)^2\bigr].
$$

Then, for either corresponding orientation,

$$
W-R=\frac{aN}{D_{ab}D_{ac}D_{bc}}.
$$

All denominator factors are positive. Thus negative $N$ means pass, positive
$N$ means shoot $H$, and zero $N$ is the mixing boundary.

For fixed $b,c$, the coefficient of $a$ in either $N$ is strictly negative.
Consequently, if a positive shooting region exists, it occurs below one
explicit accuracy threshold for the weakest player.

The two waiting values satisfy

$$
R_{LMH}-R_{LHM}
=\frac{abc(1-a)(c-b)}
       {D_{ab}D_{ac}D_{bc}}>0.
$$

Thus waiting is more attractive when the middle player follows the weakest
player. If shooting is optimal in that orientation, it is also optimal when
the strongest player follows the weakest player.

If the strongest player is perfect, $c=1$, the tests simplify to:

$$
N_{LMH}=(1-a)(1-b)^2-b,
$$

$$
N_{LHM}=(1-a)(1-b)-b.
$$

## 6. Examples

### Mosteller accuracies

For $(a,b,c)=(3/10,1/2,1)$,

$$
W=\frac3{13},\qquad
R_{LMH}=\frac{99}{260},\qquad
R_{LHM}=\frac3{10}.
$$

Thus the weakest player passes in both cyclic orientations. The two stronger
players shoot at each other.

The original repository labels are $A=L$, $B=H$, $C=M$. Its cycle
$A\to B\to C$ is therefore the $L\to H\to M$ orientation, reproducing the
[classical equilibrium](classical.md).

### A weakest player who shoots

For $(a,b,c)=(1/10,1/5,1)$,

$$
W=\frac27,\qquad
R_{LMH}=\frac{53}{350},\qquad
R_{LHM}=\frac1{10}.
$$

The weakest player shoots the strongest in both orientations. The middle
player also shoots the strongest, and the strongest shoots the middle.

### Exact mixing boundaries

For $(a,b,c)=(1/4,1/3,1)$ in the $L\to M\to H$ cycle,

$$
W=R_{LMH}=\frac13.
$$

For $(a,b,c)=(1/3,2/5,1)$ in the $L\to H\to M$ cycle,

$$
W=R_{LHM}=\frac13.
$$

In each respective example, every stationary shooting probability of the
weakest player is an equilibrium, with its shots always aimed at the strongest.
The two stronger players' actions remain uniquely fixed.

## 7. Exact evaluation and verification for any stationary candidate

This section does not assume unequal accuracies.

For each all-alive shooter $i$, let $\pi_{ij}$ be its probability of targeting
$j$. The remaining probability is a deliberate pass. Write

$$
t_i=p_i\sum_{j\ne i}\pi_{ij},
\qquad q_i=1-t_i.
$$

For distinct $i,j,k$, define the payoff vector $d^{i,j}$ after $i$ successfully
eliminates $j$:

$$
d_i^{i,j}=\frac{p_i(1-p_k)}{p_i+p_k-p_ip_k},
\qquad
d_j^{i,j}=0,
\qquad
d_k^{i,j}=\frac{p_k}{p_i+p_k-p_ip_k}.
$$

Let

$$
H_i=p_i\sum_{j\ne i}\pi_{ij}d^{i,j},
\qquad Q=q_Aq_Bq_C.
$$

For the cyclic order $i\to j\to k$, if $Q<1$, the actual continuation payoff
vector when $i$ moves next is

$$
\boxed{
V^{i}
=\frac{H_i+q_iH_j+q_iq_jH_k}{1-Q}.
}
$$

Rotating the order supplies the other two turn-state vectors. If $Q=1$, no
elimination occurs under the stationary profile, so all three actual payoffs
are zero.

The candidate is a stationary equilibrium exactly when, for each acting
player $i$,

$$
V_i^i\ge V_i^{i^+}
$$

and, for each possible target $j$ with remaining opponent $k$,

$$
V_i^i
\ge p_i d_i^{i,j}+(1-p_i)V_i^{i^+}.
$$

These comparisons must use the actual values above, with the uniquely
specified duel continuations.

### Why the inequalities suffice here

Fix one deviating player. Keep the other players' stationary strategies
fixed and attach the candidate payoff to every state, including terminal
singleton states. The inequalities imply that this value process is a
bounded nonnegative supermartingale under any unilateral deviation.

On terminating play it eventually equals the realized payoff. On infinite
play the realized payoff is zero and is therefore at most the limiting
inferior of the nonnegative value process. Fatou's lemma yields that the
deviation's expected payoff is at most the candidate initial value.

The candidate values are their actual expected payoffs, so the prescribed
profile attains those values. Starting the same argument from every turn
state verifies subgame perfection. This proof specifically uses the zero
payoff for nontermination; it is not a claim that one-step tests suffice for
arbitrary coexistence utilities.

## 8. Ties and the exact finite pure-strategy procedure

The implementation in [truel.py](../truel.py) uses an equivalent test: compare
the candidate with each player's three complete pure stationary deviations
from every turn state, keeping the other players fixed. These deviations
prescribe passing forever or always targeting one of the two opponents while
all three remain alive; optimal shooting is retained in every duel.

To justify this finite test, fix the opponents' stationary policies. There is
only one controlled all-alive state for the deviator. Conditional on firing,
the preferred target is fixed by Section 2. If an opponent fires with positive
probability, the cyclic decision lemma makes a best stationary response either
passing forever or always shooting the preferred target. Its actual values
satisfy the action inequalities, so Section 7 also bounds every behavioral
deviation. If both opponents always pass, every deviation yields either
infinite coexistence with payoff zero or one of the two duel continuation
values. Repeatedly firing at the best target attains the largest such value.
Thus a complete pure stationary best response always exists in this baseline
model, and the finite test is sufficient even for a mixed candidate.

For arbitrary positive accuracies, the duel actions remain fixed. There are
only three pure all-alive actions per player, so there are $3^3=27$ pure
stationary candidates. Evaluating each by Section 7 and retaining exactly
those satisfying all inequalities completely classifies the pure stationary
equilibria for any specified positive parameters.

The same inequalities are an exact test for any specified stationary mixed
candidate. Listing every mixed equilibrium at tied accuracies requires solving
that continuous system; the strict-order theorem is not asserted to cover
those additional degeneracies.

For example, if all three accuracies equal 1, universal passing in the
three-player state, together with shooting in every duel, is an equilibrium.
An attacker who eliminates one opponent is then eliminated by the remaining
perfect shooter before receiving another turn. Its payoff from attacking is
therefore zero, equal to its payoff from perpetual passing.

Zero accuracies are outside this note's assumptions because the duel
continuations then cease to be uniquely fixed; see the boundary classification
in [the duel note](duel.md).
