# Literature review: truels, n-uels, and survivor-set utilities

**Audit date: 6 December 2026.**

This review compares the repository's precise model with the literature. It
records what was inspected and distinguishes established ideas from specific
results requiring further priority comparison. It is not a claim that every
relevant publication has been obtained or that an unmatched result is new.
Machine-readable publication details are in [references.bib](../references.bib).

## 1. Assessment

Substantial parts of the research program have established antecedents:
sequential truels with abstention; survival versus sole victory; preferences
over survivor identities, including after one's own elimination; stationary
nonexistence; induction through smaller survivor sets; and stochastic-game
methods for equilibrium verification.

The most useful research position is a rigorous synthesis with exact
classifications and reproducible computation for a precisely specified
elimination model. Potential additions include the particular parameter
classifications, imperfect-accuracy counterexamples, four-player extension
theorem with passing, and specialized mixed-equilibrium representation. Their
novelty has not been established by this search.

The repository's mathematical proofs and its literature status are separate.
A proof reconstructed here can be correct and useful even when the theorem
or its main idea was already known. Conversely, a source title or abstract
does not justify identifying two different mathematical models.

## 2. Comparison model and evidence levels

Our model has finitely many players, fixed cyclic order, independent shots
with fixed positive accuracies, unlimited ammunition, and passing available
to every living actor. Dead players are skipped. There is no discount, shot
cost, fixed horizon, or automatic termination after consecutive passes.
The outcome is the eventual nonempty survivor set \(S_\infty\), with arbitrary
finite utilities \(u_i(S_\infty)\), including coordinates of eliminated players.

Equilibrium profiles are stationary on the physical state \((S,i)\). A
stationary Markov-perfect equilibrium must resist arbitrary unilateral
behavioral deviations from every physical state. This is a stronger
requirement than equilibrium from one initial state; it is a different
restriction from allowing history-dependent equilibrium profiles.

In the entries below:

- **Text** means the relevant primary-text passages were inspected. It does
  not mean that every proof in the source was independently verified.
- **Abstract** means a publisher abstract and publication record were read;
  the mathematical definitions and proof were not available.
- **Record** means bibliography, contents, or catalog evidence only.
- An author manuscript, institutional preprint, or third-party scan of a
  primary publication is identified when it supplies the inspected text.

### What changes the comparison

| Feature | Distinction that must be preserved |
|---|---|
| Utility | Sole victory, eventual survival, discounted survival time, and preferences over the winner are different objectives. |
| Timing | Fixed cyclic turns, a fresh random shooter, simultaneous shots, and continuous-time firing are different games. |
| Passing | Mandatory shooting removes the endogenous nontermination problem. Requiring only the strongest player to shoot also changes the action set. |
| End of play | Infinite coexistence, a finite shot budget, an exogenous stopping time, and a full round of passes ending play are different rules. |
| Equilibrium | Nash versus subgame perfection; exact versus approximate; stationary versus time-dependent or history-dependent. |
| Classification | Evaluating prescribed tactics, finding one equilibrium, proving existence, and describing every equilibrium are different achievements. |

## 3. Classical truels and utility specifications

### Mosteller (1965; Dover reprint 1987)

**Text.** Frederick Mosteller, *Fifty Challenging Problems in Probability
with Solutions*, problem 20, p. 6, solution pp. 35–36.
[Institutional scan](https://cs.emory.edu/~mic/putnam/general/50cpip.pdf);
[searchable primary-text transcription](https://djvu.online/file/n50CgHr7V4ZiO).

The statement gives the firing order and accuracies but no complete utility
table or infinite-pass payoff. The solution explicitly compares winning
probabilities. The precise criticism is incomplete preference and equilibrium
specification; saying that the solution gives no indication of its objective
would be inaccurate. A subsequent formalization does not supply missing
hypotheses to the original text.

### Knuth (1973), with 2011 addendum

**Text, through a scan/transcription; official book metadata verified.**
Donald E. Knuth, “The Triel: A New Solution,” *Journal of Recreational
Mathematics* 6(1), 1–7. Reprinted in *Selected Papers on Fun and Games*,
chapter 24, pp. 209–218.
[Author's book page](https://www-cs-faculty.stanford.edu/~knuth/fg.html);
[inspected book transcription](https://www.scribd.com/document/365469842/Selected-Papers-on-Fun-and-Games).

Page 215 distinguishes survival from receiving a prize only as sole winner.
The addendum, pp. 217–218, discusses hidden strategy assumptions, corrects
the earlier four-player reasoning, and advocates universal passing for
arbitrary \(n\) under its assumptions. It is a direct antecedent to the peace
observation, not a classification or uniqueness theorem for our stationary MPE.

### Kilgour (1973, 1975, 1977)

**Thesis: Record.** Donald Marc Kilgour, *Duels, Truels, and n-uels*,
Ph.D. dissertation, University of Toronto, 1973.
Its identity is corroborated by the 1975 paper and a
[contemporary Canadian theses list](https://files.eric.ed.gov/fulltext/ED136836.pdf),
PDF p. 53, item 19,718. The thesis text was not obtained.

**1975: Abstract.** “The Sequential Truel,” *International Journal of Game
Theory* 4, 151–174,
[DOI 10.1007/BF01780632](https://doi.org/10.1007/BF01780632).
It treats sequential truels with and without abstention and finite or
infinite duration. This is the central predecessor for the classical
heterogeneous-accuracy equilibrium problem. Exact boundary assumptions need
comparison with the full paper.

**1977: Abstract.** “Equilibrium Points of Infinite Sequential Truels,”
*International Journal of Game Theory* 6, 167–180,
[DOI 10.1007/BF01774660](https://doi.org/10.1007/BF01774660).
The abstract announces a stationary classification with preassigned duel
values and cases of stationary nonexistence. It does not establish whether
payoffs to the eliminated third player are unrestricted. Its full text is
the highest-priority missing source for our general-utility truel results.

### Kilgour and Brams (1997)

**Text, through an article scan/transcription.** “The Truel,” *Mathematics
Magazine* 70(5), 315–326,
[DOI 10.1080/0025570X.1997.11996570](https://doi.org/10.1080/0025570X.1997.11996570).
[Inspected primary-text scan](https://www.scribd.com/document/801706919/The-Truel%E4%B8%89%E4%B8%AA%E7%81%AB%E6%9E%AA%E6%89%8B%E5%8D%9A%E5%BC%88%E8%AE%BA).

Outcomes are survivor sets. Section 4, p. 320, explicitly permits preference
between opponents' survival even after one's own death. The later analysis
uses perfect marksmen and a particular preference hierarchy. Survivor-set
and posthumous preferences are therefore established ideas; unrestricted
cardinal utilities with imperfect accuracies require a separate comparison.

### Brams and Kilgour (1998); Bossert, Brams, and Kilgour (2002)

**1998: Abstract.** “Backward Induction Is Not Robust: The Parity Problem
and the Uncertainty Problem,” *Theory and Decision* 45, 263–289,
[DOI 10.1023/A:1005038921033](https://doi.org/10.1023/A:1005038921033).
Known finite duration and uncertain termination can support different
outcomes. Exact thresholds were not inspected.

**2002: Text, institutional 2000 preprint.** “Cooperative vs non-cooperative
truels: little agreement, but does that matter?”, *Games and Economic
Behavior* 40(2), 185–202,
[DOI 10.1016/S0899-8256(02)00004-0](https://doi.org/10.1016/S0899-8256(02)00004-0).
[Full preprint](https://depot.erudit.org/dspace/bitstream/000665dd/1/000048pp.pdf).
Three perfect marksmen have survivor-set/antagonist preferences over a finite
number of rounds. The paper compares noncooperative equilibria with
cooperative cores. Its \(n\) denotes rounds, not players.

### Long (2013): provenance of the present questions

**Text.** Christopher D. Long's posts
[“The Good, the Bad and the Weird: Duels, Truels and Utility Functions”](https://angrystatistician.blogspot.com/2013/08/the-good-bad-and-weird-duels-truels-and.html)
and [“Duels and the Gentleman's Draw”](https://angrystatistician.blogspot.com/2013/09/the-good-bad-and-weird-duels-and.html)
already articulate the utility-specification objection and preferences over
which opponent wins after one's elimination. The second post's duel ends
after a round of passes, so its thresholds should not be transplanted into
the current infinite-play model. These are historical project provenance,
not independent validation of the 2026 results.

## 4. Direct n-player predecessors

### Zeephongsekul (1991)

**Record; later-author characterization; secondary abstract recovered.**
P. Zeephongsekul, “Nash Equilibrium Points of Stochastic N-Uels,” in
S. Kumar, ed., *Recent Developments in Mathematical Programming*,
pp. 425–452,
[DOI 10.1201/9780429333439-28](https://doi.org/10.1201/9780429333439-28).
The [publisher preview](https://api.pageplace.de/preview/DT0400.9781000657623_A42756949/preview-9781000657623_A42756949.pdf)
confirms the chapter. An OpenAlex abstract announces stationary mixed
equilibrium existence. Kehagias (2023), Introduction and reference 10,
explicitly describes its formulation as discounted. The original chapter
was not obtained; passing rules, utility domain, and the complete theorem
scope remain unverified. A 2022 digital-reissue date must not replace 1991.

### Mastrakoulis and Kehagias (2024 preprint; 2025 chapter)

**Text: arXiv preprint and author manuscript.** “Static Nuel Games with
Terminal Payoff,” in *Mathematical Analysis, Optimization, Approximation and
Applications*, pp. 615–648,
[DOI 10.1142/9789811293009_0027](https://doi.org/10.1142/9789811293009_0027).
[arXiv:2409.01681](https://arxiv.org/abs/2409.01681);
[author manuscript](https://raw.githubusercontent.com/thanasiskehagias/MyPapers/main/books/2023MastrakoulisKehagias.pdf).

Proposition 4.2 and Algorithm 3, arXiv pp. 17–18, construct a pure stationary
equilibrium for every player count: fixed cycle, mandatory shooting,
\(0<p_i<1\), sole-winner payoff. The conclusion explicitly leaves abstention
for future work. The repository's no-passing induction is closely related.
Section 5 also contains weakest-target four-player examples. The final
34-page publisher chapter was not inspected; the author manuscript is 27 pages.

### Solan and Vieille (2003)

**Text: author-hosted publisher proof.** “Deterministic multi-player Dynkin
games,” *Journal of Mathematical Economics* 39(8), 911–929,
[DOI 10.1016/S0304-4068(03)00021-1](https://doi.org/10.1016/S0304-4068(03)00021-1).
[Full text](https://www.math.tau.ac.il/~eilons/deterministic4.pdf).

The introduction explicitly reduces n-uels with abstention, after an
elimination, to smaller games and then to stopping games with several stop
actions. Theorem 1, proof-PDF p. 5, gives subgame-perfect
\(\varepsilon\)-equilibria with time-dependent Markovian strategies.
Calendar-stage dependence is not stationarity on our physical state.
Examples 1 and 3 are relevant predecessors of cyclic truel and duel
obstructions. The precise identification of the truel cycle appears below.

## 5. Recent duel and truel work

| Source and inspected material | Scope relevant to this project |
|---|---|
| Kehagias (2023), [*On the Nash Equilibria of a Duel with Terminal Payoffs*](https://www.mdpi.com/2073-4336/14/5/62), Games 14(5), 62. **Text.** | The formal model in Section 2 has simultaneous actions, positive killing reward, negative death penalty, and zero nontermination payoff. Proposition 1 gives a unique stationary shooting equilibrium; later sections give history-dependent cooperation. It is not the full arbitrary-\(W,L,C\) alternating-duel classification. |
| Kehagias (2024), [*The Duel Discounted Stochastic Game*](https://doi.org/10.1007/s13235-023-00540-9), Dynamic Games and Applications 14, 846–864. **Abstract.** | Simultaneous and sequential discounted duels; stationary equilibrium and nonstationary cooperative equilibria. Discounting changes the objective. |
| Kehagias (2024), [*On the Nash Equilibria of a Simple Discounted Duel*](https://ord.pwr.edu.pl/assets/papers_archive/ord2024vol34no2_5.pdf), Operations Research and Decisions 34(2), 65–84. **Text.** | Simultaneous shooting and discounted per-period survival rewards. Peace and shooting can both be stationary equilibria. This differs from utility of the eventual survivor set. |
| Ilinskiy, Izmalkov, and Savvateev (2024), [*Survival of the strongest in a sequential truel*](https://journals.rcsi.science/0424-7388/article/view/258534), Economics and Mathematical Methods 60(1), 133–140. **Text, model and relevant results.** | Constructs history-dependent mixed SPE favoring the strongest in some parameter ranges. A complete consecutive round of passes ends play. That rule and the strategy class differ from ours. |
| Kehagias and Mastrakoulis (2026; online 2025), [*Stationary and Nonstationary Equilibria of Duel and Truel with Random Shooting Order*](https://doi.org/10.1007/s10957-025-02873-4), JOTA 208, article 47. **Abstract.** | Random shooter, abstention, positive/zero/negative outcome payoffs, stationary shooting and sometimes peace, and nonstationary punishment. Full text is needed to compare its utility domain; survivor-count language does not establish arbitrary survivor-identity preferences. |

## 6. General stochastic-game theory already supplies major foundations

### Exact algebraic characterization and unrestricted deviations

**Text.** Ummels and Wojtczak (2011),
[*The Complexity of Nash Equilibria in Limit-Average Games*](https://arxiv.org/pdf/1109.6220),
Theorem 8, extended-version pp. 11–12, constructs an existential-real
description of stationary equilibrium using Markov-chain and MDP equations.
Remark 14, p. 18, extends the results to stochastic transitions.

Their separate [LMCS paper](https://lmcs.episciences.org/1209/pdf),
*The Complexity of Nash Equilibria in Stochastic Multiplayer Games*,
Theorem 4.5, pp. 23–24, uses support choices, bottom recurrent classes,
polynomial payoff equations, and MDP best-response bounds.
These methods predate our software. The specialization to survivor-set
utilities is particularly direct:

**Derived identification.** Give every state with living set \(S\) stage
reward \(r_i(S,\text{actor})=u_i(S)\), and extend singleton states by
self-loops. On every play the survivor set changes at most \(n-1\) times.
Therefore

\[
\lim_{T\to\infty}\frac1T\sum_{t=0}^{T-1}r_i(S_t,\text{actor}_t)
=u_i(S_\infty).
\]

This holds even under history-dependent deviations. Finiteness of the
utility table also permits the corresponding expected-payoff identification.
Our entire utility framework is thus a finite mean-payoff game.

Requiring the general no-improvement inequalities at every state yields the
stationary MPE version. This observation handles all-pass recurrent classes
without assuming absorption. A compact formula adapted to elimination
structure can still be useful, but semialgebraic describability itself is
established general machinery.

Effective exact decision and complexity claims require rational or
explicitly represented algebraic input data. The mathematical mean-payoff
identification itself allows arbitrary finite real utilities.

### The cyclic nonexistence mechanism

**Text.** Michael Ummels, *Stochastic Multiplayer Games: Theory and
Algorithms* (2010),
[institutional thesis](https://publications.rwth-aachen.de/record/63898/files/3451.pdf),
Proposition 3.13 and Figure 3.3, printed p. 63, gives a cycle with no
stationary Nash equilibrium; Proposition 3.27, p. 75, supplies a finite-memory
SPE. It credits Kuipers et al. (2009) and mentions a related
Boros–Gurvich example.

In our cyclic utility family, take perfect accuracies and \(t=1/3\).
The successful-shot continuations are

\[
D^A=(1/3,0,1),\qquad D^B=(1,1/3,0),\qquad D^C=(0,1,1/3).
\]

They are exactly the exit vectors in that three-state cycle, and are
Solan–Vieille's Example 1 divided by three. The thesis starts with a random
choice of actor; our MPE requirement already imposes incentives at each actor
state. This is an explicit overlap, not just a resemblance.

The repository's distinct imperfect accuracies, target comparisons, and
phase thresholds go beyond this particular identification. Their priority
requires comparison with Kilgour's full generalized-truel classification.
The arbitrary-utility duel note already attributes its perfect-accuracy
obstruction to Solan–Vieille's Example 3.

### Approximate and history-dependent existence

**Text.** Flesch, Kuipers, Schoenmakers, and Vrieze (2010),
[*Subgame Perfection in Positive Recursive Games with Perfect Information*](https://dke.maastrichtuniversity.nl/gm.schoenmakers/wp-content/uploads/2015/09/SPEposrec.pdf),
Main Theorem, published p. 195: nonnegative absorbing rewards and zero
nonabsorbing rewards admit pure history-dependent \(\varepsilon\)-SPE.
Deterministic transitions admit pure exact SPE. This directly covers our
zero-draw, nonnegative singleton-payoff subclass for arbitrary player count,
but does not prove exact stationary existence.

**Text.** Kuipers, Flesch, Schoenmakers, and Vrieze (2021),
[*Subgame perfection in recursive perfect information games*](https://doi.org/10.1007/s00199-020-01260-6),
treats arbitrary signed terminal rewards with deterministic transitions.
Its approximate existence theorem must retain that transition restriction.

For our arbitrary draw vectors, a further application of Solan–Vieille is
available: at each fixed survivor set subtract its draw vector, retain an
actor's own-maximizing stopping target and its full payoff vector, and use
induction with an approximation-error budget and a stage clock after each
elimination. This is a derived route to
history-dependent approximate SPE, not a theorem quoted verbatim from that
paper and not a stationary exact-existence result.

### Geometry and complexity

**Text.** Solan (2005),
[*Subgame-Perfection in Quitting Games with Perfect Information and Differential Equations*](https://www.math.tau.ac.il/~eilons/stationary7.pdf),
and Solan and Solan (2020),
[*Quitting Games and Linear Complementarity Problems*](https://arxiv.org/pdf/1707.02598),
use continuation-payoff geometry, convex hulls, orthants, and complementarity.
The first has randomly selected actors and limiting approximate payoffs;
the second has simultaneous quitting. These are close antecedents to our
weighted separation argument, not verified identical exact cyclic-stage
theorems.

**Text.** Hansen and Sølvsten (2020),
[*∃ℝ-Completeness of Stationary Nash Equilibria in Perfect Information Stochastic Games*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2020.45),
establishes existential-real completeness in substantially broader game
classes. Such lower bounds do not automatically apply to our constrained
monotone-elimination games. Polynomial size in the expanded state graph
also does not mean polynomial size in player count.

**Text, model and main statement.** Ashkenazi-Golan, Krasikov, Rainer,
and Solan (2026),
[*The APS approach for undiscounted quitting games*](https://doi.org/10.1007/s00182-026-00982-6),
characterizes a subset of limits of approximate SPE payoffs through absorption paths.
It is useful for a future history-dependent project, but its simultaneous
quitting model does not settle our stationary cyclic problem.

## 7. Other relevant literature and model exclusions

| Publication / access | Coverage and limitation |
|---|---|
| Toral–Amengual, *Distribution of winners in truel games* (2005). **Text.** [Preprint](https://arxiv.org/abs/cond-mat/0505388). | Absorbing-chain evaluation, baseline targeting equilibrium regimes, and distributions over marksmanships. This is a computational and equilibrium antecedent for the ordinary truel, not a general arbitrary-utility classification. |
| Amengual–Toral, *A Markov chain analysis of truels*. **Indexed primary-text extracts.** [Author bibliography](https://ifisc.uib-csic.es/~raul/publications.html). | The author's list gives Sophia Antipolis proceedings, 2006; later references sometimes give Granada 2005. Extracts cover baseline equilibria and winner distributions. The complete current PDF was not obtained. |
| Amengual–Toral, *Truels, or the survival of the weakest* (2006). **Text.** [arXiv:math/0606181](https://arxiv.org/abs/math/0606181). | Reviews random and sequential truels. Its n-player simulations assume strongest-opponent targeting; they are not an all-n equilibrium existence proof. |
| Xu, *Game of the truel* (2012). **Abstract.** [DOI 10.1007/s11229-011-9956-y](https://doi.org/10.1007/s11229-011-9956-y). | Conditions for the weakest player's first-shot abstention, a variant, and changing move order. The abstract does not establish an arbitrary-utility analysis. |
| Ferguson, *Choice of Weapons for the Truel* (2002) and *Choosing Weapons for the Kinnaird Truel* (2014 filename; undated unpublished note). **Text.** [Original](https://www.math.ucla.edu/~tom/papers/unpublished/truel2002.pdf); [correction](https://www.math.ucla.edu/~tom/papers/unpublished/Truel2014.pdf). | Endogenous accuracy choices. The correction acknowledges Xu's objection to assuming the weakest always passes. It explicitly requires the strongest player to shoot and reports computational weapon-choice analysis. These are different actions and parameters from our fixed-accuracy model. |
| Archetti, *Survival of the weakest in N-person duels and the maintenance of variation under constant selection* (2012). **Text.** [DOI 10.1111/j.1558-5646.2011.01477.x](https://doi.org/10.1111/j.1558-5646.2011.01477.x). | Evolutionary n-person duels, random next shooter, abstention excluded, and several biological modifications. Earlier four-player target reasoning appears here. |
| Presman–Sonin, *The existence and uniqueness of Nash equilibrium point in an m-player game “Shoot later, shoot first!”* (2006). **Text.** [Author PDF](https://pages.charlotte.edu/imsonin/wp-content/uploads/sites/532/2013/03/JGTSpringer.pdf). | One bullet per player, continuous timing, accuracy increasing with time. Its existence/uniqueness theorem concerns a different contest. |
| Lanphier, *Duels, Truels, Gruels, and Survival of the Unfittest* (2017). **Abstract; primary metadata.** [Publisher record](https://academic.oup.com/princeton-scholarship-online/book/30716/chapter-abstract/261286444). | Target restrictions represented by graphs and repeated-hit variants; useful combinatorial extensions. No unrestricted survivor-utility theorem is inferred from the abstract. |
| Dorraki–Allison–Abbott, *Truels and strategies for survival* (2019), with 2020 correction. **Text.** [Corrected author-hosted PDF](https://www.eleceng.adelaide.edu.au/personal/dabbott/publications/NSR_dorraki2019.pdf). | Analyzes prescribed tactics of the weak player, including self-targeting and random choices, while fixing stronger players' targets. It does not classify the full equilibrium correspondence. The [correction](https://doi.org/10.1038/s41598-020-62013-y) repairs missing/misnumbered figures. |
| Kim, *Robust Pairwise n-Person Stochastic Duel Game* (2021). **Text.** [DOI 10.3390/math9080825](https://doi.org/10.3390/math9080825). | Time-varying accuracy, pairwise battlefields, and one bullet per player. Its terminology does not identify it with our unlimited-ammunition cyclic game. |
| Gkekas et al., *Learning Optimal Strategies in a Duel Game* (2025). **Text.** [DOI 10.3390/g16010008](https://doi.org/10.3390/g16010008). | Movement, distance-dependent accuracy, shooting decisions, and learning unknown parameters; different physical rules and information. |

## 8. Result-by-result status for this repository

| Repository component | Assessment after the search |
|---|---|
| Classical distinct-accuracy truel strategy | Established line of research, especially Kilgour 1975 and later Markov-chain treatments. Our derivation is a reconstruction and precise verification. |
| Survival versus sole victory; universal passing | Established distinction, explicitly present in Knuth. Pareto and full-equilibrium selection details must be stated in our exact model. |
| Survivor identity and preferences after death | Explicit prior treatment in Kilgour–Brams and Bossert–Brams–Kilgour. |
| Arbitrary-\(W,L,C\) duel classification | Exact general classification and ties have not been matched in inspected sources. Its perfect-shot nonexistence example has a direct stopping-game antecedent. |
| Recursive survivor-set framework | The reduction to stopping games is explicit in Solan–Vieille. Consistent full payoff vectors and implementation are specialized developments. |
| Stationary nonexistence in generalized truels | Established broadly by Kilgour 1977; the perfect-shot cyclic obstruction is independently identifiable in stochastic-game literature. |
| Distinct imperfect-accuracy counterexample and exact phase diagram | Specific results to compare against Kilgour's full paper; no priority conclusion yet. |
| Four-player existence with passing for every consistent lower selection | No exact match found in inspected sources. Older n-uel texts remain a material access gap. |
| Weakest-target four-player behavior | Already present in other models, including mandatory-shooting n-uels; the phenomenon alone is not new. |
| Shared quadratic equilibrium formula and global best responses | Specializations of established mean-payoff/MDP and existential-real methods. |
| Complete one-parameter flow fibers, strict guards, and perfect-shot block handling | Specialized exact representation not matched in this search; compare with complementarity and occupation-measure methods before asserting novelty. |
| Weighted separation theorem | Closely related geometry is established; its exact cyclic-stage conclusion remains to be compared. |
| All-n baseline stationary existence with passing | Unresolved in this repository. No inspected source settles the exact question, but missing texts prevent calling it a verified literature-wide open problem. |
| Certified examples and exact software | Useful reproducibility deliverables; computation alone does not establish a new mathematical theorem. |

## 9. Priority reading and concrete comparisons still required

1. **Kilgour 1977 full text.** Extract the admissible duel-value vectors,
   eliminated-player coordinates, infinite-play payoff, equilibrium
   definition, and nonexistence inequalities. Substitute our continuation
   vectors into his notation. This is needed before claiming a new
   generalized-truel classification or cyclic criterion.
2. **Zeephongsekul 1991 full chapter.** Verify discounting directly, identify
   which models allow passing, and check the exact all-state equilibrium
   claim. Later characterization as discounted is informative but does not
   replace inspection of every theorem in the chapter.
3. **Kilgour 1973 thesis and 1975 full paper.** Check all-n scope, original
   stationary-strategy restrictions, uniqueness qualifications, and ties.
4. **Kehagias–Mastrakoulis 2026 full text.** Compare its payoff parameterization,
   random-shooter equilibrium definitions, and n-player discussion.
5. **Specialized algorithmic comparison.** Relate our flow fibers and
   weighted criterion to known complementarity formulations, rather than
   treating a changed notation as a new method.

These access gaps were not filled by purchases, private correspondence, or
institutional access requests. No uninspected theorem has been assumed to
cover our model. The next research milestone is an assumption-by-assumption
comparison of those sources, followed by a narrowly stated contribution.

## 10. Search method and bibliography corrections

The search combined exact-title and DOI searches, backward reference chains,
forward citations, author publication pages, publisher records, institutional
repositories, arXiv, and contemporary thesis catalogs. Search terms included
truel, triel, n-uel, nuel, four-player duel, abstention, survivor-set utility,
stationary equilibrium, recursive perfect-information game, Dynkin game,
quitting game, complementarity, and existential-real equilibrium computation.
Recent work through the audit date was checked separately.

Primary texts support the technical comparisons. Bibliographic aggregators
were used to locate sources and recover the Zeephongsekul abstract; that
abstract is explicitly labeled as indirect evidence. Full-text availability
does not imply that every proof has been checked.

Several date and identifier issues matter:

- Mosteller's book originated in 1965; 1987 is the unaltered Dover reprint.
- Knuth's article is cited as 1973 by the original/reprint record and Kilgour
  1975; some recent bibliographies give 1972.
- Springer's record dates Kilgour's generalized sequential-truel paper to
  1977; some later references give 1978 for the same volume and pages.
- The truel review is **arXiv:math/0606181**, not physics/0606181.
- The 2025 n-uel chapter and its 2024 arXiv preprint are distinct versions.
- The random-order JOTA article is in the 2026 volume but appeared online
  on 5 November 2025.
- Current puzzle-archive pages include newly added 2026 project commentary.
  Those additions must not be mistaken for independent historical evidence.

The public repository should describe proved statements as proved here,
attribute established foundations explicitly, and reserve novelty claims for
results whose closest antecedents have been compared in full.
