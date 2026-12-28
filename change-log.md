ICMDP PAPER - SUMMARY OF CHANGES
"Intent-Constrained MDPs: Compiling User-Specified Intent into
Planning-Aware Action Admissibility" (Kulkarni, Saini, Das)

Date: 2026-11-30
From: the original arXiv manuscript (cloud-operations example, no formal
      results on the alternatives, a "Planned Evaluation" section, about
      12 pages, 25 references)
To:   the current version (main.tex, draft of 2026-11-30 17:47, IEEEtran
      journal format, 19 pages, 44 references, 6 tables, 6 figures,
      2 algorithms)
Branch: bss-paper-review (paper); code: github.com/b630-s/intent-constrained-mdp

The items are numbered continuously and grouped in the order of the paper,
followed by the code and experiments, the review rounds, and what is still
open. Statement numbers refer to the current version.


A. OVERALL FRAMING AND STRUCTURE

1.  Running example replaced throughout: the cloud-operations agent
    (Sev1 / Deploy) is now a warehouse mobile robot that shares the floor
    with human workers. Instruction: "Do not move fast when a person is
    within 2 meters." State: position, load, battery, distance to the
    nearest person; actions: slow and fast moves in four directions, Pick,
    Place, Wait, Dock.
2.  Section order rebuilt: I Introduction, II Background and Related Work,
    III Intent-Constrained MDPs, IV Language-to-Admissibility Compilation
    and Enforcement, V Why Compile Intent into the Planner (new),
    VI Versioned Intent Updates (new), VII Evaluation (new, replaces
    "Planned Evaluation"), VIII Discussion, IX Conclusion. The former
    Solution Methods section is now Section III-C.
3.  Model-centred framing: the ICMDP makes three objects explicit -
    operational availability A0, the compiled instruction rule I, and the
    rule version governing each decision. For a fixed rule it is a
    restricted-action MDP; the contribution is what the separation enables
    (one rule shared by planner, runtime gate, static checks and updates),
    not a new optimization class.
4.  What is inherited versus new is stated explicitly: Introduction
    ("For a fixed rule, the ICMDP is a restricted-action MDP solved by
    standard methods"), new Table II "What each part of the paper builds
    on and what it adds", Lemma III.6 titled "Inherited Bellman
    contraction", Section III-C ("ICMDP changes only the source of the
    mask"), Proposition V.2 called elementary, and a sentence after
    Theorem VI.3 noting which parts are standard Bellman facts.
5.  Novelty is claimed only for the combination and only against the
    systems compared (Tables I and II); the comparison is described as a
    targeted reading, not an exhaustive novelty search.
6.  IEEEtran journal front matter: standard author line with affiliations
    in footnotes, IEEEkeywords, IEEEPARstart; one shared counter for all
    numbered statements per section.
7.  Language pass by all three authors (one block each), checked so that
    no claim, qualifier, term, number, citation or formal statement
    changed; authors' own sentences added (e-commerce motivation, what we
    first tried in Section III-A, the 160x penalty gap, the small
    warm-start saving, the gate that nearly stopped the robot, the
    practical lesson in Section VIII-A).


B. ABSTRACT AND INTRODUCTION

8.  Abstract rewritten (about 240 words). It now opens with the general
    problem (agents receive natural-language instructions that restrict
    what they may do rather than merely specify what they should achieve),
    then the robot example, then why the restriction must govern both
    planning and execution.
9.  Abstract states the exact results with their conditions: critical
    penalty reaching Delta/(1-gamma) in the worst case for every optimal
    stationary policy; zero-budget CMDP exact on reachable trajectories but
    infeasible for full-support policies when an excluded action is
    reachable; sharp greedy-repair loss gamma*Delta/(1-gamma) and 11.8% in
    the simulated warehouse; simulated activation results; parser study
    (150 calls: 87 correct rules, 63 clarification requests of which 6
    unneeded, no rule disagreeing with its gold reading).
10. Introduction paragraph 2 (authors' motivation): the work grew out of
    agentic AI for e-commerce workflows; restrictions change with business
    policy and regulation, and each change must be checked before it takes
    effect and be traceable afterward to the decisions it governed.
11. Research question broadened to planning as well as action selection,
    including later changes to the restriction; scope stated positively
    (statewise action prohibitions; general partial observability and
    cumulative resource constraints excluded).
12. "Three gaps" paragraph made fair to the alternatives: a penalty above a
    problem-dependent threshold does guarantee compliance; a zero budget is
    exact but rules out full-support policies once an excluded action is
    reachable; a runtime guard alone leaves the planner unaware.
13. Off-topic paragraph with unrelated co-author citations removed.
14. Contributions list rewritten as five items mapped to Sections III-VII:
    model and trust boundary; static analysis; exact characterizations of
    the alternatives; versioned updates; reproducible simulation and
    parser study.


C. SECTION II - RELATED WORK AND PRELIMINARIES

15. Related work expanded from 25 to 44 references, each checked against
    its proceedings page or abstract. Added among others: CaStL, SELP,
    Safety Chip, Lang2LTL, nl2spec, KnowNo, Yang et al. and Lou et al.
    (natural-language constraints), Chua et al., Winston et al.,
    Zwerdling et al., Wang et al., SafeVLA, probabilistic and partially
    observable shielding, online and adaptive shielding, dynamic shielding
    for parametric specifications (Corsi et al. 2025), runtime assurance
    and safety filters, state-wise constrained RL (Zhao et al.), exact
    penalties (Bertsekas; P3O), safe value functions (Massiani et al.),
    PID Lagrangian methods, post-shielding loss (Brorholt et al.).
16. Table I compares the closest language-to-policy and constraint
    pipelines on input, decision artifact, use in planning, runtime gate
    and update treatment.
17. Positioning wording made precise: shields that adapt to environment
    changes or within a parametric family are distinguished from replacing
    the specification with a new rule at an operator's request; Winston et
    al.'s translation is human-guided; Yang/Lou learn constraint
    representations or costs; state-wise CMDPs acknowledged as the closest
    formal precedent.
18. Preliminaries tightened: Bellman optimality operators; a positive
    budget can still incur violation cost on some trajectories; zero
    budget gives almost-sure compliance only from rho; POMDP sentence
    corrected; distributions on actions written D(A) to avoid a clash with
    the transition kernel P.
19. Bibliography cleaned: duplicates and unused entries removed, author
    names and pages corrected, url fields dropped.


D. SECTION III - MODEL, FEASIBILITY, OPTIMALITY

20. Standing assumptions A1-A5 introduced and referenced by every result:
    observability, correct availability, specification correctness,
    global feasibility, trusted enforcement (A5 now includes the resolver
    and static checker, and requires rule activation, result installation,
    hold transitions and action authorization to be linearizable).
21. Definition III.1 states a finite ICMDP; the rule I is compiled from an
    operator's instruction (the operator never supplies I directly).
22. Global feasibility (Definition III.3) and forward feasibility
    (Definition III.4) defined. When A4 is relaxed to forward feasibility,
    actions are restricted to those whose successors stay forward-feasible
    almost surely (closes a gap: otherwise the Bellman maximum could pick
    an admissible action that leads to a dead end).
23. Proposition III.5 "Enforcement by construction" states the main
    guarantee once, for the executed policy whether stationary or not; the
    empty-set fallback is distinguished from the update hold.
24. Example III.2 states that the rule is checked at decision boundaries
    and is not a continuous-time collision-avoidance guarantee.
25. Section III-C (solution methods): masked value iteration with the
    epsilon-optimal stopping rule, masked Q-learning (mask in exploration
    and in the bootstrap target), masked softmax for policy gradients; no
    new convergence claim for learning.


E. SECTION IV - COMPILATION, STATIC ANALYSIS, ENFORCEMENT

26. Small typed prohibition language with an explicit grammar; validator
    resolves aliases, grounds units (6 ft = 1.8288 m), rejects unknown
    actions or fields, missing values, wrong types and empty output;
    never reads a missing value as false.
27. New Lemma IV.2: normal form, composition by union, monotonicity of
    admissible sets and optimal values.
28. New Definition IV.3 and Theorem IV.4 "Compile-time certification":
    feasibility, vacuity, redundancy and relative restrictiveness checks;
    soundness, exactness under a stated surjectivity condition (generally
    not met by interval domains over a finite state space), and
    coNP-completeness with the input model spelled out (rational constants
    in binary).
29. New Example IV.5: conflicting instructions ("never stop in a fire-exit
    doorway" plus "do not move within 0.5 m") reported with a witness
    before activation; a vacuous instruction flagged.
30. Floating-point caveat stated: the theorem uses exact rationals; the
    released checker uses floating point.
31. Fig. 1 redrawn: trust boundary, static checks, versioned rule store
    with hold, clarify/conflict path, version-tagged replanning; caption
    states which parts are untrusted.
32. Algorithm 1 (intent activation) and Algorithm 2 (runtime gate) added.
    Algorithm 1 now: takes the receipt time of the message; fails closed
    (activates only when infeasibility is certified unsatisfiable, so a
    solver timeout cannot activate a rule); resolves edits against the
    active specification and rejects unnamed removals; installs the
    specification together with the compiled rule atomically; leaves hold
    only if nothing is pending or unresolved; installs a planner result
    atomically only if its version is still active.
33. Algorithm 2 records an audit entry per decision; planner output cannot
    affect compliance, and missing or invalid planner output invokes the
    fallback.
34. Specification correctness versus enforcement correctness separated:
    misreadings can over- and under-restrict at once; the gate guarantees
    enforcement under A5 and the audit trace lets it be checked.
35. New Section IV-E and Proposition IV.6 "Robust enforcement" for
    certified set-valued state estimates (assumption A1'), with sound
    three-valued (Kleene) evaluation; the computed set may be smaller than
    the exact robust set; fast motion is excluded whenever a worker within
    2 m cannot be ruled out.


F. SECTION V - WHY COMPILE INTENT INTO THE PLANNER (NEW)

36. Theorem V.1 "Critical penalty and silent relaxation": exact critical
    penalty lambda* = max over excluded pairs of [Q_I*(s,a) - V_I*(s)]^+;
    above it every optimal stationary policy complies, at it (if positive)
    an excluded action ties, below it none complies; worst case exactly
    Delta/(1-gamma), attained; a penalty silently relaxes the rule at any
    reached state with an empty admissible set.
37. Proposition V.2: the zero-budget CMDP encodes the rule on reachable
    trajectories (elementary); new sentence: under A4 the CMDP and the
    ICMDP have the same optimal return.
38. Proposition V.3: full-support policies (e.g. softmax with finite
    logits) cannot meet a zero budget when an excluded action is
    reachable; feasibility is approached, if at all, only in the limit;
    the masked parameterization meets it exactly under A4.
39. Example V.4 (urgent delivery: perimeter versus shared aisle) shows a
    runtime-only gate losing value.
40. Theorem V.5 "Greedy runtime repair": admissibility and dominance; no
    loss when an unconstrained optimal rule is already admissible; sharp
    worst-case loss gamma*Delta/(1-gamma) (supremum); a runtime-only gate
    can drive a forward-feasible start into a dead end. Scope limited to
    this repair rule (not lookahead guards or shields).


G. SECTION VI - VERSIONED INTENT UPDATES (NEW)

41. Definition VI.1 "Versioned ICMDP": each version keeps both its
    validated specification and its compiled rule (needed for correct
    revocation, since different specifications can compile to the same
    rule).
42. Definition VI.2 "Update latencies": activation, enforcement and
    optimization latency, each defined only if its end event occurs.
43. Update protocol: deterministic hold on an authenticated instruction
    channel; one message at a time; resolver formula
    g_new = (g_old \ D) u B with each removal naming a unique active
    prohibition; the hold is released only after an activation or an
    authorized withdrawal with nothing pending or unresolved; rejected
    instructions stay unresolved until clarified or withdrawn;
    version-tagged replanning so stale planner results are discarded; the
    validated rule can be rendered for operator confirmation.
44. Theorem VI.3 "Versioned updates": version-relative compliance for
    every modeled action dispatched; loosening keeps old policies
    admissible; tightening gives monotone warm-started value iteration
    with rate gamma^k; stale repair after a tightening loses at most
    gamma*Delta/(1-gamma) (sharp).
45. Sharper bound (new): the greedy-policy loss after k warm-started
    iterations is gamma^(k+1)*||V_old* - V_new*||/(1-gamma), without the
    usual factor 2, because the warm-start error is one-sided; proof is
    self-contained and checked numerically on the instance.
46. Wet-floor example: the wet-floor prohibition is added by union, so
    revoking only it restores the proximity rule.


H. SECTION VII - EVALUATION (NEW)

47. Simulated warehouse: 15 x 12 grid of 0.5 m cells, shared aisle,
    perimeter route 2.5 m from the aisle, one worker (stay probability
    0.9), 2700 states, 11 actions, gamma = 0.95, Delta = 10.1. Layout
    chosen so the rule changes the route (disclosed in Threats).
48. Table III (baselines, exact values under the original reward and
    Monte Carlo rates): unconstrained, penalties lambda = 1 and 10,
    zero-budget CMDP (matches V_I* to 1e-11), runtime-only gate (complies
    but loses 11.8% of value and 9% of deliveries), ICMDP with and
    without gate.
49. Fig. 2 (penalty sweep): critical penalty 1.2586, about 160 times below
    the worst-case 202; no excluded action in any of the 2700 states just
    above it.
50. Fig. 3 (runtime-only loss): 0.4% to 20.1% as the worker becomes more
    stationary; largest per-state loss 4.58 against the worst case 191.9.
51. Fig. 4 and Table IV (end-to-end activation, 300 rollouts each):
    tightening enforced from the next decision (0% violations with the
    gate, 30.9% without); rejected instructions keep the robot on hold;
    out-of-order planner results discarded by version (46.3 against 31.4
    deliveries per 1000 decisions). Warm start saved 11% of iterations
    for tightening and 7% for loosening.
52. Fig. 5 (perception noise): point-estimate masking violates on 2.1-4.9%
    of decisions; the robust gate never violates but nearly stops the
    robot; planning with the robust sets recovers most of the throughput.
53. Table V (validation and static checks under three invariants): false
    conflicts removed by true invariants, genuine conflict flagged at
    every level; 6.5 ft rule strictly weaker than 2 m (also on model
    states); timings disclosed as best of five (full report, 38 ms) and
    single runs (scaling, where large specifications were infeasible).
54. Table VI (parser study): 50 author-written instructions, one language
    model, three calls each; 87 correct, 57 appropriate and 6 unneeded
    clarifications, 0 wrong; 6 correct outputs carry a static flag under
    field bounds alone (disclosed); scored by decision to ask, not
    question quality; no error rate estimated.
55. Fig. 6 (Q-learning, five seeds): masked learning executes no excluded
    action during training; a compliant penalty still violates during
    unmasked epsilon-greedy exploration; presented as an illustration of
    compliance, not a return advantage.
56. Reproducibility footnote names the code and results revisions and the
    commands; check_theory.py verifies the implemented identities and
    inequalities on the instance.


I. SECTION VIII - DISCUSSION, AND SECTION IX - CONCLUSION

57. Discussion restructured: What the Results Show, Threats to Validity,
    Limitations. Claims carry their conditions (stationary optimality,
    baseline reachability, greedy repair only).
58. Threats to Validity: one warehouse family; six one-factor variants
    (effects persisted; runtime-only loss 1.8-15.8%, critical penalty
    0.49-1.72 against bounds 101-505); bounds hold under their
    assumptions while measured sizes are floor-specific; simulated time,
    no concurrency, complete specifications (resolution and unresolved-
    instruction tracking specified but not exercised), no physical robot.
59. Limitations: the gate enforces instructed restrictions and complements
    the robot's safety functions; static checks establish properties of
    the rule but not agreement with the user's meaning (A3); general
    beliefs (for example chance-constrained admissibility) are future
    work; the update hold costs availability.
60. Conclusion: restricted-action MDP positioning, coNP-complete static
    checks, the exact results with conditions, what the simulation
    illustrated, e-commerce workflows as future work, and what remains
    untested (instruction resolution, concurrency, operators' phrasing,
    real perception, physical robot).


J. CODE AND EXPERIMENTS

61. Public code repository github.com/b630-s/intent-constrained-mdp (MIT
    licence, the three authors): validator, compiler, static checks,
    runtime gate, solvers, activation protocol, ten experiments (E1-E10),
    figures, pinned dependencies, one-command reproduction.
62. Implementation fixed to match the paper: empty admissible set ends in
    the external hold; validator contract (omitted condition, empty
    output, non-numeric values rejected); audit check no longer counts an
    ungated decision as compliant.


K. REVIEW ROUNDS

63. Several independent review rounds (correctness, positioning,
    experiments, presentation) were run and triaged item by item; only
    changes that narrowed a claim, stated an assumption or fixed an error
    were adopted. Every proof was re-derived, every number re-checked
    against the stored results, and the paper kept at 19 pages.


L. REVIEW ROUND 2026-12-21 (CRITICAL REVIEW; EDITS APPROVED ONE AT A TIME)

Source: critical-review-findings-claude.md (project root): Angle 1 M9,
Angle 2 Test 5, Angle 3 F1, consolidated fix list item 2. Paper repository
only (branch review-2026-12-21-step1, created from three-way-collab-dec-2026);
the code repository was not used for these edits.

64. Tie-breaking of the runtime gate stated (Phase 1, Step 1).
    main.tex, Section V-C, end of the paragraph after Eq.
    \eqref{eq:gate_policy} (after "the theorem bounds the loss."): new
    remark that the maximizer need not be unique, that Theorem
    \ref{thm:runtime_gap} holds for every choice among tied actions, that
    $V^{\mathrm{gate}}$ can depend on the choice, and that the experiments
    take the lowest-indexed maximizer in the implementation's fixed action
    ordering.
    main.tex, Section VII, baselines paragraph ("the post-posed shield are
    determined exactly"): now says the shield is determined once the
    tie-breaking rule of \eqref{eq:gate_policy} is fixed (lowest-indexed
    maximizer).
    Reason: the measured warehouse gate loss ($11.8\%$) is one outcome of
    a rule the paper did not state; the bound is unaffected. No number,
    table, figure or reference was changed. The lowest-index statement was
    checked against the released code at commit 277a24c and is to be
    rechecked at the tagged release. Still open (Phase 2): report the loss
    as a range over tie-breaking rules.
65. Change log renamed from change.log to change-log.md (owner's request,
    2026-12-21). The pattern *.log in .gitignore had kept the old name
    out of git; the new name is tracked. Items 1-64 are unchanged.
66. Bibliography (Phase 1, Step 2a): 15 entries added to references.bib.
    They are not cited in main.tex yet; the related-work step will cite
    them. Bandits: kleinberg2010sleeping, li2010contextual,
    amani2019linear. Almost-sure constraints: sootla2022saute,
    castellano2022reinforcement. Shielding: koenighofer2025shields,
    hameldelecourt2025probabilistic, dalal2018safe. LLM-agent
    enforcement and benchmarks: wang2026agentspec, chen2025shieldagent,
    yao2025taubench, ji2023safety. Supervisory control:
    ramadge1989control. Action masking and safe-RL survey:
    kanervisto2020action, gu2024review.
    Reason: review Angle 2 (bandit and shielding literature missing).
    Fields were checked against publisher, PMLR, AAAI, CACM, dblp or
    arXiv records. No existing entry was changed, so the printed
    reference list is unchanged until the new keys are cited.
    Not done: corsi2025dynamicshield stays arXiv-only because the ATVA
    2025 proceedings details (volume, pages, DOI) could not be
    verified; the icmdp2026code note waits for the code release tag;
    the patent was not added.
67. Claim about the compared systems bounded (Phase 1, Step 2b).
    main.tex, Introduction (about l.171-175): "separates three objects
    that no system we compare keeps fully apart, and none of them
    versions the rule" is split into the definition of the three
    objects and a bounded statement: Table \ref{tab:related_positioning}
    sets the ICMDP beside a targeted set of nine close precedents,
    judged from their published descriptions; in that set none keeps
    the three objects fully apart and none offers versioned validation
    and atomic activation of a changed rule.
    main.tex, Conclusion (about l.2670): the same claim ("None of the
    systems we compared") is scoped to the nine precedents of the table.
    Reason: review M3 and Angle 2 item 1: the sentence read as a
    universal claim. The comparison in the table is by features from the
    papers; only shielding is also run (Section \ref{sec:evaluation}).
    No table row, number or reference changed. Still open: rows for
    dynamic shields (Corsi et al.), AgentSpec and ShieldAgent in the
    table, after which "nine" must be updated in both places; the
    wording of "We formulate" in the abstract (about l.95).
68. Positioning paragraph reworded (Phase 1, Step 3).
    main.tex, Related Work, "Positioning of this work" (about
    l.476-487): after "...has no language front end." four sentences
    are added. They (i) name the two mechanisms in shielding terms:
    planning or learning on $\cA_I(s)$ is preemptive shielding and the
    runtime gate is a post-posed shield; (ii) note that the same
    restriction can be written as a zero-budget CMDP or a probability-one
    constraint; (iii) note that for $\gamma=0$ the problem is the choice
    of the best admissible action per state, a bandit with state-
    dependent arms, where the gate is optimal and the bound of Theorem
    \ref{thm:runtime_gap} vanishes; and (iv) say that what ICMDP adds is
    the arrangement around these mechanisms. The remaining sentences are
    unchanged.
    references.bib: no change. Five entries added in Step 2a are now
    cited: jansen2020probshields, koenighofer2025shields,
    kleinberg2010sleeping, sootla2022saute, castellano2022reinforcement.
    Reason: review Angle 2 (shielding, CMDP and bandit families): the
    paragraph said only that shielding lacks a language front end and
    did not say which parts of ICMDP are existing mechanisms.
    No number, theorem, table or figure changed. Still open: Table I
    rows for Corsi et al., AgentSpec and ShieldAgent, then "nine".
69. Table I and related work extended with three precedents (Phase 1,
    Step 4).
    main.tex, Table \ref{tab:related_positioning}: rows added for dynamic
    shields (Corsi et al.), after the Shielding row, and for AgentSpec
    (Wang et al.) and ShieldAgent (Chen et al.), after the Zwerdling et
    al. row. The cells follow the published descriptions of the papers.
    main.tex, Related Work (about l.449-452): three sentences on
    AgentSpec and ShieldAgent added to the paragraph on enforcement at
    execution.
    main.tex, Introduction (about l.174) and Conclusion (about l.2684):
    "nine" becomes "twelve", the number of rows of the table other than
    ICMDP. One row (Yang et al., Lou et al.) covers two works.
    references.bib: no change. wang2026agentspec and chen2025shieldagent,
    added in Step 2a, are now cited; corsi2025dynamicshield was already
    cited.
    Reason: review Angle 2 (shielding and LLM-agent enforcement
    families): these three are the nearest recent precedents that the
    table lacked. No number, theorem or figure changed. The claim in the
    Introduction and Conclusion is unchanged in form and now covers
    twelve rows. Still open: cite-only additions from the Figures 2 to 5
    comparison.
70. Project instructions file added (Phase 1, Step 5).
    .claude/CLAUDE.md (new file, committed): the owner's three standing
    rules, the draft, approve and commit workflow used for items 64 to
    69, repo facts (ignored PDFs and figures/, the page budget under 20
    pages, bibliography checks) and pointers to this log and the
    hand-off note. It holds no dated state.
    No paper text, number, reference or figure changed.
    Reason: owner's request, so that a new session starts from the same
    rules.
71. Published comparisons for Figs. 2 to 5 added (Phase 1, Step 6).
    main.tex, Section \ref{sec:evaluation}, one short addition per place:
    baselines paragraph (about l.2174): results are related to published
    ones by direction and mechanism, not by value, since no cited work
    reports on this model;
    Fig. \ref{fig:penalty} (about l.2316): the finite critical penalty is
    set beside the exactness theorem of Zhang et al.
    (\cite{zhang2022p3o}); their threshold is the norm of the optimal
    multiplier, and no equality with $\lambda_I^*$ is claimed;
    Fig. \ref{fig:gap} (about l.2340): "lowest-indexed tie-breaking"
    added, and the direction of the loss set beside the comparison of
    shielding during and after learning in \cite{brorholt2023hybrid};
    Fig. \ref{fig:updates} (about l.2404): the gated rate is zero by
    construction, as in \cite{corsi2025dynamicshield}, whose adaptation
    times and handover the figure does not test;
    Fig. \ref{fig:noise} (about l.2488): \cite{scarbro2025conformal}
    applies the intersection of \eqref{eq:robust_set} to conformal
    prediction sets, with a probabilistic guarantee and a similar cost
    in progress.
    references.bib: scarbro2025conformal added (RV 2025, LNCS 16087,
    pp. 213--232). corsi2025dynamicshield changed from arXiv-only to its
    proceedings entry (ATVA 2025, LNCS 16145, pp. 157--179), which closes
    the open point of item 66. zhang2022p3o, already present, is now
    cited. The printed list goes from 46 to 48 references.
    Checked: volume, pages and DOI against Springer, ACM or dblp
    listings; the claims against extracts of the arXiv versions, not full
    readings. Springer's own
    citation line dates the ATVA volume 2026; the entry uses 2025, as
    dblp and the authors do.
    No theorem, table, figure or reported number changed. No published
    number is quoted. Not covered: Fig. \ref{fig:qlearning}.
72. Reference list set at the IEEEtran size (Phase 1, Step 6).
    main.tex, preamble (l.16): \renewcommand{\bibfont}{\footnotesize}
    after natbib. IEEEtran sets its reference list in \footnotesize, but
    natbib replaces that environment and printed it at the text size.
    Reason: page budget. The paper goes from 21 to 20 pages with item 71
    included and no text cut; without this line it stays at 21.
73. [BSS] Change marking for co-author review (2026-12-23).
    main.tex, preamble (l.30-38): \usepackage{soul}, \sethlcolor{red!20},
    \soulregister for \cite, \ref and \eqref, and two macros:
    \bss{...} prints its text on a light red background, and \bsscut prints
    a small red triangle where text was cut. All [BSS] edits from item 74 on
    use them. For the final version, replace the two definitions by
    \newcommand{\bss}[1]{#1} and \newcommand{\bsscut}{}.
74. [BSS] No count of the compared works.
    main.tex, Introduction (l.183): "a targeted set of twelve close
    precedents" became "a targeted set of close precedents"; Conclusion
    (l.2745): "Among the twelve close precedents in" became "Among the close
    precedents in".
    Reason: Table \ref{tab:related_positioning} has twelve comparison rows,
    but one row covers two works (Yang et al. and Lou et al.), so it
    compares thirteen. The table itself shows the set.
75. [BSS] gamma = 0 remark cut from the Positioning paragraph.
    main.tex, Section II (l.541): the sentence "For $\gamma=0$ it reduces to
    choosing the best admissible action in each state, a bandit whose
    available arms depend on the state \cite{kleinberg2010sleeping}; the gate
    is then optimal, and the loss bound of Theorem~\ref{thm:runtime_gap}
    vanishes." was removed (marked \bsscut).
    Reason: correct but low value; "sleeping bandit" concerns learning
    unknown rewards, while the model here is known. Saves about three lines.
    kleinberg2010sleeping stays in references.bib, no longer cited.
76. [BSS] Tie-breaking stated once in the evaluation; cross-check under the
    same rule.
    main.tex, Section VII baselines (l.2181): "(the shield once the
    tie-breaking rule of~\eqref{eq:gate_policy} is fixed, here the
    lowest-indexed maximizer)" became "(the shield with ties
    in~\eqref{eq:gate_policy} broken by lowest index)"; (l.2186) "and the
    gate's value" became "and, with the same tie-breaking, the gate's value";
    Fig. \ref{fig:gap} paragraph (l.2337): "(Fig.~\ref{fig:gap},
    lowest-indexed tie-breaking)" became "(Fig.~\ref{fig:gap})". The
    statement in Section V (after eq. \eqref{eq:gate_policy}) is unchanged.
    Reason: three mentions reduced to two. The cross-check agrees only under
    a common tie rule: exact ties occur, and in a clean install with the
    pinned versions MDPtoolbox's rounding (about 1e-12) chose other tied
    actions in 13 states, giving a gate value of 5.058 against 5.261 (the
    5.100 in the 2026-12-22 hand-off note is the same effect). Fixed in the
    code (item 79).
77. [BSS] Brorholt et al. merged into the explanation; tie range reported.
    main.tex, Fig. \ref{fig:gap} paragraph (l.2342): "... slows the robot
    down. Brorholt et al.~\cite{brorholt2023hybrid} report the same
    direction for learned agents: those shielded during learning
    outperformed those shielded only afterward, whose learned strategy
    contradicted the shield." became "... slows the robot down, as Brorholt
    et al.~\cite{brorholt2023hybrid} observed for agents shielded only after
    learning. Ties matter as well: in 48 states several admissible actions
    share the best unconstrained value. Lowest-index tie-breaking is here
    also the best choice among them; the worst choice loses 75.7\% at the
    default setting."
    Reason: Brorholt et al. are already cited for this point in Section V.
    The tie range is new: choosing among tied actions is an MDP restricted
    to the tie sets, so the best and worst gate values are exact optima.
    Warehouse default: $V_I^*=5.963$, lowest index 5.261 (11.8\% loss, the
    reported value and also the best tie choice), worst 1.450 (75.7\%);
    across Fig. \ref{fig:gap} the worst choice loses 53.5 to 79.0\%.
    FrozenLake: ties do not change the gate's value. Numbers from code
    results/e3_gap.json (item 79); the bound of
    Theorem~\ref{thm:runtime_gap} holds for every tie choice (checked).
78. [BSS] Corsi et al.: no claim that Fig. 4 tests neither.
    main.tex, Fig. \ref{fig:updates} paragraph (l.2409): ", who also time
    the online adaptation and treat safe handover between specifications;
    Fig.~\ref{fig:updates} tests neither." became ", which also switch
    specifications online."
    Reason: the evaluation does time activation (25.1 ms) and tests the
    switch between rule versions, so "tests neither" undersold it; shorter.
    Items 73-78: 20 pages, no undefined references or BibTeX warnings, no
    overfull boxes; items 75-78 free about five lines.
79. [BSS] Code revision d0e51a2: one tie rule, tie range, reproducible setup.
    Code repo (github.com/b630-s/intent-constrained-mdp), commits d74c4e6
    (source), 835193a (results and figures), d0e51a2 (CI):
    greedy choices (planner policy, runtime-only gate, gate repair) take the
    lowest action index among actions within 1e-9 of the best
    (icmdp/solvers.py, TIE_TOL), so rounding no longer decides exact ties;
    E3 records the gate's value under the best and the worst tie choice
    (the numbers of item 77); check_theory.py has 37 checks (ties, tie range,
    repair consistency added), all pass; crosscheck.py (E12) uses the same
    decision rule, agrees to 4.75e-12 and fails with exit code 1 on a
    mismatch; README gives the setup in a fresh virtual environment; GitHub
    Actions installs requirements.txt on Linux and Windows and runs both
    checks on every push (passing). All results were regenerated in a clean
    environment with the pinned versions: identical to the previous run
    except timings; the five figures are pixel-identical.
    references.bib, icmdp2026code: note "Revision a46ac86" became
    "Revision d0e51a2".
    main.tex, timings from the new run (timings vary between runs):
    Scenario A (l.2402) median 25.1~ms became 24.5~ms; static checks
    (l.2553) at most 38.2~ms became 36.0~ms; random specifications
    (l.2555) at most 16.7~ms became 15.1~ms.
    figures/: regenerated files copied from the code repo.
    20 pages, no undefined references or BibTeX warnings, no overfull boxes.
80. [BSS] FrozenLake: the stricter instruction worded as tested (review of
    75379c9).
    main.tex, FrozenLake setup (l.2111): "never move where a slip could take
    you into a hole" became "never take a move that can land in a hole";
    Table \ref{tab:domains} (l.2295): "slip into a hole" became "can land in
    a hole".
    Reason: the tested rule excludes a move if any of its three outcomes,
    the intended direction or either slip, enters a hole; the old wording
    suggested the two slips only. The reported 8 empty states (7
    nonterminal) belong to the rule as tested. Under the slips-only reading
    the rule gives 6 (5) and is also infeasible; not added.
81. [BSS] Tie-breaking: tolerance stated, percentages kept together.
    main.tex, abstract (l.118): "it lost 11.8\%" became "it lost at least
    11.8\%" (lowest-index tie-breaking is the best tie choice here, so every
    tie choice loses at least that much); baselines (l.2181): "up to
    $10^{-9}$" added to the tie rule; Results (l.2348): "with lowest-index
    ties," before the largest state loss of 4.58; Discussion (l.2678-2680):
    "on our floor 11.8\% ... and up to 20.1\% for a nearly stationary
    worker" became "on our floor with lowest-index ties 11.8\% ... (75.7\%
    with the worst tie choice) and up to 20.1\% across the mobility sweep".
82. [BSS] Route explanation not categorical; Brorholt et al. in their own
    sentence.
    main.tex, Fig. \ref{fig:gap} paragraph (l.2340): "the ICMDP planner
    takes the perimeter" became "the ICMDP planner sometimes takes the
    perimeter"; (l.2342-2344) ", as Brorholt et al. observed for agents
    shielded only after learning." became ". Brorholt et al. report the same
    direction for learned agents shielded only after learning."
    Reason: from $\rho$, the perimeter carries about 11\% of the discounted
    state occupancy under the ICMDP optimum and under 1\% under the
    runtime-only gate ($p_{\mathrm{stay}}=0.9$ and $0.98$); a count of first
    loaded crossings (perimeter on 22.2\%) agrees. Item 77 had tied
    Brorholt et al.'s finding to our route mechanism. No number is added to
    the paper.
83. [BSS] Code revision a4188cb.
    Code repo: commit 5351268 describes the FrozenLake rule as coded ("Never
    take a move that can land in a hole (in the intended direction or by a
    slip)", key can_land_in_hole); a4188cb reruns E11, whose numbers are
    unchanged. GitHub Actions checks pass.
    references.bib, icmdp2026code: "Revision d0e51a2" became "Revision
    a4188cb".
    Items 80-83: 20 pages, no undefined references or BibTeX warnings, no
    overfull boxes.
84. [BSS] Affiliation location for S. Das.
    main.tex, author footnote (l.92): "S. Das is with Columbia University"
    became "S. Das is with Columbia University, New York, NY, USA", as for the
    other two authors (the institution's city and country). 20 pages.
85. [BSS] Figures easier to read at print size; captions to match (figure
    review); code revision a56ca5c.
    Code repo: plots.py only (2c97473), figures regenerated (a56ca5c); no
    result changed. Fig. \ref{fig:penalty}: a marker at every sampled
    penalty weight (was every third), so the transition is not read as more
    finely sampled than it was. Fig. \ref{fig:gap}: y-axis extended so the
    legend sits below both curves. Fig. \ref{fig:noise}: shorter legend
    labels ("point gate", "robust gate", "robust plan + gate"), so the
    figure fits the column (274 pt wide before, scaled down by LaTeX; now
    234 pt); panel (a) in percent. Fig. \ref{fig:qlearning}(b): the $V_I^*$
    legend entry, whose sample sat near zero, replaced by a label at the
    right end of the dashed line at 5.96.
    main.tex, captions: Fig. \ref{fig:penalty} "Markers: the sampled
    weights."; Fig. \ref{fig:gap} "The gate breaks ties by lowest index,
    here the best tie choice; at $p_{\mathrm{stay}}=0.9$ the worst tie
    choice loses 75.7\% instead of 11.8\%."; Fig. \ref{fig:noise} "The
    point and robust gates act on the exact-state ICMDP policy; robust
    planning plans on the certified sets." and "(a) Fraction" became "(a)
    Percent"; Fig. \ref{fig:qlearning} "and $V_I^*$ dashed".
    references.bib, icmdp2026code: "Revision a4188cb" became "Revision
    a56ca5c". figures/: the five regenerated files.
    Not changed: Fig. \ref{fig:updates} (its caption already defines the two
    events); no panel cut (a single panel would save no height).
    20 pages, no undefined references or BibTeX warnings, no overfull boxes.
86. [BSS] Parser instructions described as author-curated.
    main.tex, abstract (l.121) and Conclusion (l.2770): "50 author-written
    instructions" became "50 author-curated instructions"; Results, parser
    paragraph (l.2589): "We wrote 50 instructions" became "We assembled and
    reviewed 50 instructions"; (l.2590) "recorded the specifications we
    would accept as correct" became "checked the specifications we accept as
    correct"; (l.2613) "instructions we wrote" became "instructions we
    curated".
    Reason: the authors reviewed and adopted the 50 instructions and their
    gold readings (code repo, icmdp/parser_set.py); "curated" states that
    exactly. README.md: the same wording. No number changed.
    20 pages, no undefined references.
87. Bandit case stated after Theorem \ref{thm:runtime_gap} (2026-12-23).
    main.tex, Section V, discussion of Theorem \ref{thm:runtime_gap}
    (l.1818): "assumes actions that the rule will exclude." became "assumes
    actions that the rule will exclude; in a contextual
    bandit~\cite{li2010contextual}, where actions do not affect the next
    state, it loses nothing."
    Reason: item 75 removed the only mention of bandits. This states when
    the loss of the runtime-only gate cannot occur, at the result it
    explains, and does not bring back the sleeping-bandit remark. If $\cP$
    does not depend on the action, $\gamma\sum_{s'}\cP(s'|s,a)V(s')$ is the
    same for every action, so $Q_0^*(s,\cdot)$ and $Q_I^*(s,\cdot)$ have
    the same maximizers over $\cA_I(s)$, and the gate is optimal for every
    tie choice and every $\gamma$.
    li2010contextual, already in references.bib, is now cited. Marked with
    \bss{...}. 20 pages, no undefined references or BibTeX warnings, no
    overfull boxes.
88. Yellow change marking for P. Kulkarni's edits (2026-12-23).
    main.tex, preamble (l.31-41): \pk{...} prints text on a yellow
    background and \pkcut a small yellow triangle where text was cut;
    \bss and \bsscut stay red for the [BSS] edits. The clause of item 87
    (l.1822) moves from \bss to \pk. For the final version, also replace
    the two definitions by \newcommand{\pk}[1]{#1} and
    \newcommand{\pkcut}{}. README.md, change marking: \pk and \pkcut added.
89. Runtime-gate loss in the abstract tied to its setting; cause of the
    worst tie choice (review finding M9).
    main.tex, abstract (l.121): "it lost at least 11.8\% of the optimal
    value in a simulated warehouse" (item 81) became "it lost 11.8\% of the
    optimal value in our default warehouse simulation, even with the most
    favorable tie-breaking,". Reason: "at least" holds for every tie choice
    at the default setting only; the paper reports 0.4\% at
    $p_{\mathrm{stay}}=0$ and 1.8\% with fast moves of two cells.
    README.md, main results: same wording.
    Fig. \ref{fig:gap} paragraph (l.2354): "the worst choice loses 75.7\%"
    became "the worst choice, waiting for the worker instead of moving
    slowly, loses 75.7\%". Checked on code a56ca5c: in 12 of the 48 tied
    states a slow move ties with $\operatorname{Wait}$, and changing only
    these 12 gives $V^{\mathrm{gate}}(\rho)=1.450$; the other 36, between
    two slow directions, leave it at 5.261. No reported number changed.
90. Cumulative limits named in Limitations (review finding M5).
    main.tex (l.2740): "cumulative limits (refund caps, rate limits),"
    added to what requires state augmentation, an extended language, or
    discretization.
91. Supervisory control and viability theory (review finding M3).
    main.tex, Section II (l.468): "Supervisory control
    \cite{ramadge1989control} likewise disables events to enforce a
    specification, and viability theory \cite{aubin2011viability} studies
    the states from which constraints can be met indefinitely." added after
    the sentence on runtime assurance and safety filters.
    references.bib: aubin2011viability added (2nd ed., Springer, 2011;
    checked against the Springer record); ramadge1989control, already
    present, is now cited.
92. Repeated text cut to stay at 20 pages (marked \pkcut).
    main.tex, abstract (l.124): "each parsed three times with the same
    outcome," cut (stays in Table \ref{tab:parser}), and "no accepted rule
    disagreed with its gold reading" became "and no wrong rule" (defined in
    the same table; the full sentence stays in the Conclusion).
    Section II (l.449): "These approaches keep expected cumulative cost as
    their main way of representing a constraint." cut after the merge with
    item 86, which had brought the paper to 21 pages; the paragraph opens
    with the same point.
    Section II (l.478): "; ICMDP adds a validated path from natural
    language to the compiled rule, checks before activation, and versioned
    updates" cut; the Positioning paragraph says it.
    Discussion (l.2697): "All of this used existing solvers; the
    differences came from which components had access to the rule and its
    current version." cut; the next sentence draws the same lesson.
    Items 88-92: 20 pages, no undefined references or BibTeX warnings, no
    overfull boxes.
93. [BSS] Red change marking for B. Saini's edits switched off.
    main.tex, preamble (l.31-39): \newcommand{\bss}[1]{\hl{#1}} became
    \newcommand{\bss}[1]{#1}, and \bsscut now prints nothing; the comment
    above them says so. The \bss{...} and \bsscut wrappers stay in the
    text, so the edits can still be found. The yellow marking for
    P. Kulkarni's edits is unchanged. No wording changed; 20 pages, no
    undefined references or BibTeX warnings, no overfull boxes.
94. Final version of main.tex: author order, change marking removed
    (2026-12-26).
    Author order: first and third author exchanged. Byline (l.79) "Parag
    Kulkarni, Baljeet Saini, and Subhabrata Das" became "Subhabrata Das,
    Baljeet Saini, and Parag Kulkarni"; the three \thanks notes follow the
    same order, wording unchanged; pdfauthor in the PDF metadata (l.26)
    likewise.
    Change marking: the preamble block (soul, \sethlcolor, \soulregister,
    \bss, \bsscut, \pk, \pkcut) and its comment to co-authors removed; 34
    \bss{...} and \pk{...} wrappers replaced by their contents, and 6
    \bsscut and \pkcut marks deleted. This supersedes items 73, 88 and 93.
    references.bib, icmdp2026code: author field in the same order.
    README.md: the same author order; the change-marking section removed.
    No wording or number changed: the body is identical to the previous
    version once the markers are ignored. 20 pages, no undefined references
    or BibTeX warnings, no overfull boxes.
95. Index Terms revised (2026-12-26).
    main.tex, Index Terms (l.119-121): "Runtime Enforcement" and "Shielding"
    added; "Intent Constraints" removed, since "Intent-Constrained MDP
    (ICMDP)" covers it. Eight terms, in alphabetical order. Requested by
    P. Kulkarni. "Contextual Bandit" was tried and left out.
    Reason: shielding is the closest existing method and runtime enforcement
    is a main component. 20 pages, no undefined references or BibTeX
    warnings, no overfull boxes.
96. Code citation names the tagged version (2026-12-26).
    references.bib, icmdp2026code: note "Revision a56ca5c" became "Version
    1.0 (revision a56ca5c)". Tag v1.0 of the code repository points to
    a56ca5c, so the cited code and all results are unchanged. The revision
    stays because no DOI has been issued yet. 20 pages, no undefined
    references or BibTeX warnings, no overfull boxes.
