# The alternating duel: sole-survivor utility

## 1. Scope and rules

This note resolves the two-player continuation game for the initial stationary
truel model. The results are elementary consequences of the specified rules; no
novelty claim is made.

Players A and B have known accuracies `p` and `q`. Initially assume

\[
0<p\leq 1,\qquad 0<q\leq 1.
\]

They alternate turns. On a turn, the living shooter either targets the opponent
or deliberately passes. A targeted shot succeeds independently with the
shooter's accuracy. A hit eliminates the opponent and ends the game. There is
no time discount, ammunition constraint, or rule ending the game after passes.

The sole survivor receives 1; the eliminated player receives 0. If neither is
ever eliminated, both receive 0. Thus each player maximizes the probability of
being the sole survivor.

A **stationary randomized strategy** is a fixed probability of shooting on each
of the player's turns while both are alive. Write these probabilities as
`x` for A and `y` for B. Pure stationary strategies have probabilities in
`{0,1}`. Randomization here means fixed conditional action probabilities, without
conditioning on previous actions, misses, or the number of turns.

The equilibrium requirement applies from **both** possible turn states: A to
move and B to move. A stationary Markov-perfect equilibrium is a stationary
profile that is a Nash equilibrium in each continuation state. Section 4
verifies the resulting profile against complete unilateral deviations.

## 2. Values of every stationary profile

Define the effective elimination probabilities per turn

\[
\alpha=px,\qquad \beta=qy,
\qquad
\Delta=\alpha+\beta-\alpha\beta
       =1-(1-\alpha)(1-\beta).
\]

If `alpha = beta = 0`, nobody can eliminate the opponent under the profile,
and both payoffs are 0. This case must be evaluated directly, rather than by
substituting into a formula with denominator zero.

If \(\Delta>0\), the probability of surviving a complete two-turn cycle without
an elimination is \((1-\alpha)(1-\beta)<1\). The duel therefore ends almost
surely. Summing the geometric series gives:

| Next player | A's winning probability | B's winning probability |
|---|---:|---:|
| A | \(\alpha/\Delta\) | \((1-\alpha)\beta/\Delta\) |
| B | \((1-\beta)\alpha/\Delta\) | \(\beta/\Delta\) |

For example, from A's turn, A wins on its first turn with probability
\(\alpha\), on its second with probability
\((1-\alpha)(1-\beta)\alpha\), and so on. The two entries in each row sum to 1.

## 3. Complete stationary equilibrium classification

### Theorem

For \(p,q>0\), the unique stationary Markov-perfect equilibrium, allowing
stationary randomization, is

\[
\boxed{x=y=1.}
\]

In particular, neither deliberate passing nor a mixture involving passing
occurs at either decision state in a stationary equilibrium.

### Proof

Fix \(\beta>0\). From A's own-turn state, its payoff as a function of its
effective shooting probability is

\[
f(\alpha)=\frac{\alpha}{\alpha+\beta-\alpha\beta},
\qquad
f'(\alpha)=\frac{\beta}{(\alpha+\beta-\alpha\beta)^2}>0.
\]

Consequently A's unique stationary best response from its own-turn state is
\(x=1\). The symmetric conclusion holds for B whenever \(\alpha>0\).

If both players shoot with positive probability in equilibrium, these two
observations force \(x=y=1\).

If exactly one player shoots with positive probability, the other player's
payoff is 0. From that player's own-turn state, changing to shooting gives a
strictly positive winning probability, so the profile is not an equilibrium.

If neither shoots, both receive 0. Either player can change to always shooting
against the permanently passing opponent and win almost surely, obtaining 1.
Thus this profile is not an equilibrium either.

These cases exhaust all stationary profiles. Section 4 establishes that
\((1,1)\) is indeed an equilibrium, even when deviations are not required to
be stationary. \(\square\)

### Best responses to a stationary opponent

For positive own accuracy, the stationary best-response correspondence is:

| Opponent's effective shooting probability | Best response from one's own-turn state |
|---|---|
| Positive | Shoot with probability 1 |
| Zero | Any fixed positive shooting probability; all give eventual victory with probability 1 |

Against a permanently passing opponent, different positive shooting
probabilities differ in expected duration, but duration has no utility cost in
this model. Passing forever still gives 0 and is not a best response.

The theorem concerns equilibrium in every turn state. It should not be
confused with uniqueness of an initial-state-only Nash equilibrium. For
example, if A moves first and \(p=1\), A immediately ends the game; B's
prescription at its unreached turn can be arbitrary in an initial-state Nash
profile. Requiring optimality from B's turn removes that ambiguity.

## 4. Equilibrium values and verification of complete deviations

Set

\[
D=p+q-pq=1-(1-p)(1-q)>0.
\]

At equilibrium the complete value table is:

| Next player | A's winning probability | B's winning probability |
|---|---:|---:|
| A | \(p/D\) | \((1-p)q/D\) |
| B | \((1-q)p/D\) | \(q/D\) |

The terminal values are `(1,0)` if A survives and `(0,1)` if B survives.

We now fix B to always shoot and verify A's optimality against any complete
unilateral deviation. This is a verification argument; the equilibrium
strategies being classified remain stationary.

Let A's candidate values in the two living states be

\[
v_A=\frac pD,
\qquad
v_B=\frac{(1-q)p}{D}.
\]

At A's turn, shooting has continuation value

\[
p+(1-p)v_B=v_A,
\]

whereas passing has value

\[
v_B=v_A-\frac{pq}{D}<v_A.
\]

At B's turn, B's prescribed shot preserves the candidate expected value:

\[
(1-q)v_A=v_B.
\]

Assign value 1 to A's victory and 0 to its elimination, and freeze terminal
states. Under any A deviation, including history-dependent randomized choices,
the resulting candidate-value process is a bounded supermartingale.

Moreover, absorption occurs almost surely under every such deviation. If the
game has not ended, B continues receiving turns and shooting with accuracy
\(q>0\). Reaching and surviving B's first \(n\) shots requires all of them
to miss, so that event has probability at most \((1-q)^n\), which tends to
zero. Bounded convergence therefore gives

\[
\mathbb E[\text{A's realized payoff}]
\leq v_{\text{initial turn}}.
\]

Always shooting attains equality. The symmetric argument verifies B's
optimality. The argument starts at either turn state and after every feasible
history, establishing subgame perfection of the stationary profile.

The strict own-turn difference

\[
\boxed{\frac{pq}{D}>0}
\]

also shows that passing at a current turn, even if followed by an optimal
continuation, is strictly worse than shooting against an opponent who always
shoots. No unproved infinite-horizon one-stage-deviation principle is needed.

## 5. First-mover advantage and duration

Holding the two accuracies fixed, either player's gain from shooting first
rather than second is

\[
\boxed{\frac{pq}{p+q-pq}.}
\]

This is strictly positive for positive accuracies. It does not imply that the
less accurate player is favored merely because that player shoots first.
For example, when A shoots first, A has the larger winning probability exactly
when

\[
p>(1-p)q,
\quad\text{equivalently}\quad
p>\frac{q}{1+q}.
\]

Let \(T\) count the number of turns through and including the successful shot.
At equilibrium every turn is a shot. Write \(r=(1-p)(1-q)\). Starting with A,
for \(k\geq0\),

\[
\Pr(T=2k+1)=r^k p,
\qquad
\Pr(T=2k+2)=r^k(1-p)q.
\]

In particular,

\[
\Pr(T>2k)=r^k,
\qquad
\boxed{
\mathbb E[T\mid\text{A first}]=\frac{2-p}{D},
\quad
\mathbb E[T\mid\text{B first}]=\frac{2-q}{D}.
}
\]

These expectations follow either from the distribution or from
\(t_A=1+(1-p)t_B\), \(t_B=1+(1-q)t_A\).

## 6. Boundary cases

Perfect accuracy is already included in the theorem. If A is perfect and
shoots first, A wins immediately. If B shoots first against a perfect A, B
wins with probability \(q\), and A wins with probability \(1-q\).

Zero accuracy is outside the main positive-accuracy hypothesis and changes
uniqueness. For completeness, the stationary Markov-perfect equilibria are:

| Accuracies | Equilibrium shooting probabilities \((x,y)\) | Payoffs from either turn state |
|---|---|---|
| \(p>0,q>0\) | \((1,1)\) | The table in Section 4 |
| \(p>0,q=0\) | \(x\in(0,1],\ y\in[0,1]\) | \((1,0)\) |
| \(p=0,q>0\) | \(x\in[0,1],\ y\in(0,1]\) | \((0,1)\) |
| \(p=q=0\) | Every \((x,y)\in[0,1]^2\) | \((0,0)\) |

When only one player has positive accuracy, every positive stationary shooting
probability for that player gives eventual victory almost surely; the other
player cannot affect the survivor set. When both accuracies are zero, nobody
can ever become the sole survivor from the two-player state.

## 7. The Mosteller continuation values

For \(p_A=3/10\), \(p_B=1\), \(p_C=1/2\), the resolved duel values are:

| Surviving pair | First shooter | Winning-probability vector in the displayed pair order |
|---|---|---|
| \((A,B)\) | A | \((3/10,7/10)\) |
| \((A,B)\) | B | \((0,1)\) |
| \((A,C)\) | A | \((6/13,7/13)\) |
| \((A,C)\) | C | \((3/13,10/13)\) |
| \((B,C)\) | B | \((1,0)\) |
| \((B,C)\) | C | \((1/2,1/2)\) |

These are consistent with the [classical truel calculation](classical.md).

## 8. Consequence for the next truel stage

For three positive accuracies under the same sole-survivor utility, every
stationary Markov-perfect equilibrium must prescribe shooting in all six duel
decision states. The duel analysis therefore fixes every two-player
continuation, including which survivor shoots first.

Only the three decisions with all players alive remain. Each player has three
pure actions there: pass, target one opponent, or target the other. Hence the
pure stationary truel classification reduces from the unrestricted
\(3^3 2^6=1728\) profiles to

\[
\boxed{3^3=27}
\]

candidates with the forced duel continuations attached. Determining which of
those candidates are equilibria, and then classifying stationary mixtures in
the three-player state, are the next tasks. This note resolves the duel; it
does not assert a complete truel classification.
