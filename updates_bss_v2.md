ICMDP Paper - Change Log (bss v2)

Baseline: main.tex and references.bib as copied on 2026-11-23 (previous version kept as old_v1_main.tex and old_v1_references.bib).
Branch: bss-paper-review
Goal: a rigorous, relevant, publication-worthy paper, upgraded in phases.

Phase plan

1. Phase 0 - Clean-up and fixes (done, 2026-11-23).
2. Phase 1 - Restructure the flow and replace the running example with a robotics example (done, 2026-11-23).
3. Phase 2 - Rigor and core results: add the formal results R1-R6, gather all assumptions into one numbered list, and fix the rigor gaps (done, 2026-11-23).
4. Phase 3 - Algorithms, simulation and results: pseudocode, simulation code for the warehouse example, experiments, plots and tables (done, 2026-11-24, except the LLM parser study).
5. Phase 4 - Discussion, references and formatting: a deeper Discussion section, verification of every reference, an overall formatting pass and a final proofread (done, 2026-11-24, except the final proofread and the off-topic citations decision).
6. Phase 5 - Critical correctness review, simulator sensitivity and selling points (done, 2026-11-24).
7. Phase 6 - External review (Codex) addressed (done, 2026-11-24, except the items listed at its end).
8. Phase 7 - Length review and novelty framing: cuts marked, then applied; inherited-versus-new made explicit (done, 2026-11-24, except the off-topic paragraph, Pending 2).

2026-11-23 - Phase 0: fixes

1. Related Work, "Language-derived objectives" paragraph: restored the missing subject of the sentence "Chua et al. [x] infer reward and constraint functions...". The text had read "...decision artifacts infer reward...".
2. Bibliography: removed the duplicate entry Jothimurugan2025SpecRL, which is the same paper as jothimurugan2025specification. The intro citation now points to jothimurugan2025specification, so the paper is listed once.
3. Bibliography: corrected the author name in Wang2025LearningToAsk from "Juluan, Shi" to "Shi, Juluan".
4. Related Work: sentences that began with a bare numeric citation ("[3] proposed...") now name the authors before the citation: Puterman; Sutton and Barto; Achiam et al.; Garcia and Fernandez; Roy et al.; Je-Gal et al.; Winston et al.; Dzeparoska et al.
5. Introduction: shortened the long "Recent work..." paragraph to a brief motivation (Chua, Jothimurugan, Zwerdling, Wang) and moved it to just before the contribution statement, so it leads into the contributions.
6. Introduction: the "finite negative reward" paragraph now directly follows the paragraph it argues from, instead of sitting after the related-work material.
7. Introduction: merged the two consecutive paragraphs that both stated the central contribution into one.
8. Related Work: added Zwerdling et al. (policy documents compiled into deterministic tool-call guards; runtime only), Wang et al. (unsafe behavior under ambiguous instructions, which motivates the validator's reject-and-clarify behavior) and Zhang et al. (SafeVLA, constrained learning for vision-language-action models).
9. Table I (positioning): added a row for Zwerdling et al.: NL input yes, deterministic tool-call guards, runtime only, runtime gate yes, update treatment not central.
10. Introduction, contribution item (2): section references now include the versioned update protocol.
11. Fig. 1 (lifecycle): changed to a full-width figure (figure*) at natural size, so the labels are readable; widened the "Rule evaluation" box so its formula fits on one line; moved the state node so its arrow no longer crosses the "policy/action proposal" label.
12. IEEEtran formatting: removed \date, which IEEEtran journal mode ignores; merged the abstract into one paragraph; keywords now use the IEEEkeywords environment.

2026-11-23 - Phase 1: restructure and robotics example

1. New section order:
   I Introduction
   II Background and Related Work
   III Intent-Constrained MDPs (model, feasibility, optimality)
   IV Language-to-Admissibility Compilation and Enforcement
   V Why Compile Intent into the Planner (new)
   VI Versioned Intent Updates (new)
   VII Solution Methods and Analysis
   VIII Evaluation (new)
   IX Discussion
   X Conclusion
2. New Section V, "Why Compile Intent into the Planner": brings together the three alternatives the paper argues against. V-A Reward Penalties holds the "finite negative reward" argument. V-B Zero-Budget CMDP Encoding holds the CMDP proposition and remark, moved from Section III. V-C Runtime-Only Enforcement holds the planner-versus-gate argument and the runtime-only example, moved from the old Solution Methods section.
3. New Section VI, "Versioned Intent Updates": brings together the Dynamic Intent material (from Section III) and the Update Protocol (from Section IV).
4. Section III-B is renamed "Optimality"; the CMDP material moved to Section V-B.
5. New Section VIII, "Evaluation": describes the planned simulated warehouse environment, the six baselines and the metrics (replacing the old Planned Evaluation subsection), plus a Results subsection that is a placeholder for Phase 3.
6. Introduction rewritten to follow the new flow. The robotics motivating example comes first, then a new paragraph on three ways existing approaches fall short (finite penalty, expected-cost CMDP, runtime-only guard), then related motivation, then the contribution statement. The contribution list now has five items mapped to Sections III-VII, followed by a roadmap sentence for Sections VIII-X.
7. Running example replaced throughout: the cloud-operations agent (Sev1 / Deploy) is now a warehouse mobile robot sharing the floor with human workers.
   State: position, load, battery, distance to the nearest person d_h.
   Actions: slow and fast moves in four directions, Pick, Place, Wait, Dock.
   A0: walls and shelves, gripper state, pick, packing and charger locations.
   Rule I_prox: "Do not move fast when a person is within 2 meters."
8. Robotics example: Section IV-B now shows the validator resolving the alias "move fast" to four actions, unit grounding ("6 feet" becomes 1.83 m), and a missing threshold ("near a person") returning bottom and asking for clarification. The temporal-restriction examples are now an emergency-stop cooldown and a docking-attempt limit.
9. Robotics example: the dynamic-intent update is now the wet-floor rule I_2 ("no fast motion anywhere until further notice"), which replaces the deployment freeze.
10. Robotics example: the runtime-only example is now an urgent delivery choosing between the open perimeter route and a narrow shared aisle with a picker. The numbers are unchanged.
11. Robotics example: the Wait action replaces DoNothing in the simple feasibility remark, with a "fire-exit doorway" instruction as an example of breaking that guarantee.
12. Abstract, keywords (AI Alignment replaced by Robot Autonomy), the partial-observability limitation (noisy perception of d_h) and the conclusion updated to match the robotics framing.
13. Added macros \Move, \Afast, \Iprox and \dhum for the running example.
14. Removed dead, commented-out copies of the old single-column table and figure; they remain in old_v1_main.tex and git history.
15. Added LaTeX TODO comments marking where the Phase 2 results go (R1 in V-A, R2 in V-B, R3 in V-C, R4 after IV-B, R5 in VI-B) and the Phase 3 algorithms and results.

Note: the paper is 12 pages; page 12 holds the end of the reference list.

2026-11-23 - Phase 2, step 1: assumptions and Section V results (R1, R2, R3)

1. Section III-A: new "Standing assumptions" paragraph with numbered assumptions A1 Observability, A2 Correct availability, A3 Specification correctness, A4 Global feasibility, A5 Trusted enforcement. It replaces the earlier "Unless stated otherwise..." paragraph.
2. Section III-A: new Proposition III.1 "Enforcement by construction". It states the main guarantee once, formally: under A1 and A5 every executed action lies in A_I(s_t); with A2 and A3 no executed action is unavailable or excluded by the user; under A4 the fallback is never invoked. Includes a proof.
3. Section III-B: the Bellman contraction result is now Lemma III.1 (added a lemma environment) and cites A4 instead of restating feasibility. References updated in Section VII.
4. Section V: added common notation (R_min, R_max, Delta, baseline optimal V_0* and Q_0*) and the bound Delta/(1-gamma) on any value difference.
5. Section V-A, new Theorem V.1 "Exact-penalty threshold and silent relaxation" (R1), with full proof:
   (a) under A4, a penalty lambda > Delta/(1-gamma) makes every optimal policy admissible, and V_lambda* = V_I*;
   (b) for every finite lambda, some feasible ICMDP's penalized optimum takes an excluded action;
   (c) when A_I is empty somewhere, the penalized problem silently violates the rule without reporting infeasibility.
   Followed by an interpretation with warehouse numbers (penalty above 100 for gamma = 0.9, above 1000 for gamma = 0.99).
6. Section V-B, new Proposition V.2 "Full-support policies cannot meet a zero budget" (R2), with proof. Discussion: finite-logit softmax policies are never feasible when an excluded action is reachable, primal-dual methods only approach feasibility asymptotically, and masking attains it exactly.
7. Section V-C: defined the runtime-only gate policy (Eq. 16: best admissible action by unconstrained Q_0*). New Theorem V.2 "Runtime-only enforcement" (R3), with full proof:
   (a) the gate is admissible and no better than V_I*;
   (b) the gate is optimal when some unconstrained optimal policy already obeys the rule;
   (c) the gap V_I* - V_gate can approach gamma Delta/(1-gamma), a fraction gamma of the largest possible value difference (perimeter-versus-aisle construction);
   (d) without A4, the gate reaches a state with an empty admissible set from a forward-feasible start, with probability one.
   Followed by an interpretation, and why the runtime gate is still needed alongside planning.
8. Section IX-B, Scope and Limitations: replaced the restated assumption list with a reference to Proposition III.1 and A1-A5; the limitation paragraphs are tagged with the assumption they concern (A3, A1).
9. Section IV-C: the trust-boundary sentence now cites A1, A5 and Proposition III.1.
10. Introduction: the "three ways fall short" paragraph now points to Section V; contribution items (1) and (3) now state the standing assumptions and the three results.
11. Abstract and Conclusion: now state the three results (penalty threshold, zero-budget infeasibility, runtime-only gap and dead end).

Note: the paper is now 14 pages (was 12) because of the new theorems and proofs.

2026-11-23 - Phase 2, step 2: static analysis of compiled rules (R4)

1. New Section IV-C "Static Analysis of Compiled Rules", between Structured Intent and Compilation (IV-B) and Validation and Runtime Enforcement (now IV-D).
2. Defined the prohibition condition phi_a^g of each action (the disjunction of all prohibitions on a).
3. New Lemma IV.1 "Normal form, composition, and monotonicity", with proof:
   (a) the compiled rule permits a exactly when phi_a^g is false;
   (b) the union of two specifications compiles to the intersection of their rules;
   (c) adding prohibitions only shrinks admissible sets and cannot increase the optimal value.
4. Declared availability: baseline availability A0 is written as per-action preconditions alpha_a in the same condition language (like robot skill preconditions), together with a domain invariant iota_x.
5. New Definition IV.2 "Static checks":
   - the infeasibility formula (satisfied exactly by states with an empty admissible set);
   - vacuous prohibitions;
   - redundant prohibitions;
   - "at least as restrictive" (g' is at least as restrictive as g), used to classify updates as tightening or loosening.
6. New Theorem IV.1 "Compile-time certification" (R4), with proof:
   (a) soundness: an unsatisfiable infeasibility formula certifies A4; vacuous prohibitions never exclude an available action; redundant prohibitions can be removed; "at least as restrictive" implies smaller admissible sets;
   (b) exactness: when the schema matches the state space, each check is an equivalence, and a satisfying assignment is a concrete counterexample state;
   (c) complexity: all four checks are coNP-complete. Membership holds because atoms compare a field with a constant; hardness is by reduction from propositional unsatisfiability with one action and Boolean fields.
   Followed by a practical paragraph: instruction-sized formulas are easy for SAT/SMT solvers; counterexamples become clarifying questions; the checks are conservative over the schema and complement forward feasibility; they are unavailable when an LLM emits actions or code directly.
7. New Example IV.1 "Detecting conflicting instructions" (warehouse): "never stop in a fire-exit doorway" plus "do not move when a person is within 0.5 m" conflict in a doorway, and the checker returns that witness before activation. "Do not pick in the packing area" is flagged as vacuous. The wet-floor rule is shown to be at least as restrictive as the proximity rule.
8. Grammar (Eq. 15): added the always-true condition (top), needed for unconditional prohibitions such as the wet-floor rule.
9. Algorithm 1, step 4: runs the static checks before activation; if the rule is infeasible, it reports the witness and stays on hold.
10. Section VI-B, Update Protocol: candidates are statically checked, and the "at least as restrictive" relation classifies the update as tightening, loosening or neither before activation.
11. Section IV-D: the first enforcement requirement now includes the static checks.
12. Introduction contribution item (2) and the abstract: state compile-time certification and its coNP-completeness.
13. Proof correction made during review: Theorem IV.1(a) now states vacuity as "never excludes an available action", so the converse in part (b) is valid. Part (b) now proves the converse for each check separately.

Note: the paper is now 15 pages.

2026-11-23 - Phase 2, step 3: guarantees across updates (R5)

1. Section VI-A: defined tightening and loosening updates (inclusion of admissible sets), certified at compile time by the "at least as restrictive" check of Theorem IV.1.
2. Section VI-A: the three latencies are now a formal Definition VI.1 "Update latencies", with activation, enforcement and optimization times t_r, t_a, t_e, t_o. Eq. 18 follows from the definition and excludes optimization latency.
3. New Section VI-C "Guarantees Across Updates". It defines the stale proposal policy (Eq. 20): the best admissible action under the new rule, ranked by the old Q-values.
4. New Theorem VI.1 "Versioned updates" (R5), with proof:
   (a) version-relative compliance: under A1 and A5, every action from the enforcement time onward obeys the new rule, whatever proposal policy is used;
   (b) loosening updates: old policies remain admissible, the gate never overrides the old optimal policy, and the optimal value can only increase;
   (c) tightening updates: value iteration started from the old optimal values decreases monotonically, stays an upper bound on the new optimum, converges at rate gamma^k, and every intermediate greedy policy is admissible with loss at most 2 gamma^(k+1) ||V_old* - V_new*|| / (1-gamma);
   (d) stale proposals stay compliant but can lose up to gamma Delta/(1-gamma); Theorem V.2(c) is the special case where the old rule is unrestricted.
   Followed by an interpretation, and the warehouse case: the wet-floor update is tightening (resume value iteration from V*_I1); restoring the proximity rule when the floor dries is loosening (the wet-floor policy stays compliant).
5. Introduction contribution item (4): states the update guarantees.
6. Section VII-B, "Changing constraints": refers to Definition VI.1 and Theorem VI.1.
7. Fixed an over-wide equation in Theorem VI.1(c) by splitting it over two lines.

Note: the paper is now 16 pages.

2026-11-23 - Phase 2, step 4: state uncertainty (R6) and rigor gaps (Phase 2 complete)

1. New Section IV-E "Enforcement under State Uncertainty". It introduces assumption A1' (a set-valued state estimate that contains the true state, e.g. a distance interval with a certified error bound) and the robust admissible set (Eq. 16): the intersection of A_I(s) over the estimate.
2. New Proposition IV.1 "Robust enforcement" (R6), with proof:
   (a) under A1' and A5, a gate using the robust set executes only actions in A_I(s_t) for the true state;
   (b) larger estimates give smaller robust sets, and a single-state estimate recovers A_I(s);
   (c) three-valued (Kleene) evaluation of the compiled conditions over per-field intervals gives a sound subset of the robust set in linear time, so it fits the fast enforcement loop.
   Followed by the warehouse case (estimate 2.3 m with error bound 0.5 m: fast motion is excluded, so the robot slows when it cannot rule out a nearby worker), the cost (more empty sets, so more fallbacks), and probabilistic beliefs left as future work.
3. Section IV-B: new paragraph on the deliberate limits of the core language. Only prohibitions (state-local safety) are expressible; obligations, deadlines and liveness need state augmentation (e.g. a timer field) or are out of scope. Action arguments are handled by discretization or by typed argument fields phi(s, theta), to which the static analysis extends; this is contrasted with Winston et al., who condition on tool arguments natively.
4. Section VI-B, Update Protocol: the hold is now triggered deterministically by any message on a designated instruction channel, not by the untrusted parser judging whether an instruction "may alter admissibility". Algorithm 1, step 1 updated to match.
5. Hard admissibility condition is now stated once: Pi_I (Eq. 7) is defined as the set of policies satisfying Eq. 4, instead of restating the condition.
6. Hedging removed:
   - the Section IV-D "under-specification" bullet now says A3 fails and Proposition III.1 still guarantees compliance with the compiled rule, but not with the user's intent;
   - Table II's ICMDP guarantee cell now reads "Hard exclusion under the active compiled rule (Proposition III.1)".
7. Section IX-B, Scope and Limitations: new "Expressiveness" paragraph; the "Partial observability" paragraph now refers to Proposition IV.1, and only probabilistic beliefs without a certified bound remain as future work.
8. Introduction contribution item (2): mentions sound enforcement from set-valued state estimates.

Note: the paper is 16 pages. Phase 2 is complete. The paper now has the standing assumptions A1-A5 (plus A1'), Proposition III.1, Lemma III.1, Lemma IV.1, Theorem IV.1, Proposition IV.1, Theorem V.1, Propositions V.1-V.2, Theorem V.2 and Theorem VI.1.

2026-11-24 - Phase 3: algorithms, simulation and results

1. Pseudocode: replaced the enumerated Algorithm 1 (a theorem-style block) with four algorithmicx floats (packages algorithm, algpseudocode, stmaryrd):
   Algorithm 1 Intent activation (slow timescale): hold, parse, validate, compile, static checks with witness, nonemptiness and forward feasibility, tightening or loosening label, atomic activation, asynchronous replanning from the old values;
   Algorithm 2 Runtime admissibility gate (fast timescale): Kleene evaluation on the state estimate, fallback, pass or repair the proposal, audit entry;
   Algorithm 3 Intent-filtered value iteration with an explicit initial value (cold or warm start) and the standard epsilon-optimal stopping rule;
   Algorithm 4 Masked Q-learning (masked exploration, masked bootstrap, execution through the gate).
2. Section IV-A: new paragraph introducing Algorithms 1 and 2. Section VII: Algorithm 3 follows the value-iteration equation; Algorithm 4 replaces the Q-learning update equation.
3. Proposition IV.1(c): introduced the notation [[phi]] for the three-valued value of a condition on an estimate, used in Algorithm 2.
4. New simulation package sim/ (Python, NumPy, SciPy, Matplotlib):
   icmdp/spec.py: typed language, validator v_x (schema, types, unit grounding), compiler c, Kleene evaluation, static checks by exhaustive search over representative assignments;
   icmdp/warehouse.py: warehouse ICMDP (2700 states, 11 actions);
   icmdp/rules.py: instruction set with raw parser outputs, including three malformed ones;
   icmdp/solvers.py: value iteration, exact policy evaluation, zero-budget CMDP linear program, tabular Q-learning;
   icmdp/runtime.py: runtime gate (none, point estimate, robust), rollouts with perception noise and versioned updates;
   experiments.py (E1-E7), plots.py, run_all.py, README.md, requirements.txt.
   Results are written to sim/results/*.json and figures to figures/*.pdf.
5. Simulation model, chosen so that the instruction actually changes the route: cells of 0.5 m; a two-cell shared aisle between pick and packing stations; 4-row shelving blocks so that the perimeter's long legs are 2.5 m from the aisle and its route is 10 cells longer; one worker who stays put with probability 0.9; slow moves cover 1 cell, fast moves up to 3. Earlier layouts with a short perimeter gave a negligible runtime-only gap because the perimeter was also within 2 m of the worker.
6. Section VIII rewritten with results:
   VIII-A environment as implemented (battery and Dock omitted);
   VIII-B six methods and metrics (exact V(rho), exact discounted violation count, Monte Carlo violation rate, deliveries per 1000 decisions, gate override rate, 95% confidence half-widths);
   VIII-C seven results paragraphs, two new tables and five new figures.
7. Table III (baselines): unconstrained policy excludes on 37.1% of decisions; penalty lambda = 1 still 3.5%; zero-budget LP equals V_I* = 5.963 to 1e-11 but takes 1.52 s versus 0.09 s for value iteration; the runtime-only gate is compliant but 11.8% below V_I* with 9% fewer deliveries and 58% overrides.
8. Fig. penalty (Theorem V.1): the penalized optimum matches V_I* from lambda of about 1.44, far below the sufficient threshold 202; the exact penalty is instance dependent.
9. Fig. gap (Theorem V.2): the runtime-only loss grows from 0.4% to 20.1% as the worker becomes more stationary; for the doorway rule, which never binds, V_gate = V_I* = V_0* (part (b)).
10. Fig. updates (Theorem VI.1): activation in 1.9 ms plus 8.3 ms to build the admissible sets; warm-started value iteration is monotone and inside the bound, saving 11% of the iterations (304 versus 343); without the gate the stale policy violates on 31% of decisions during the 40-decision optimization interval, with the gate on none; the gated stale policy is worth -0.56 against V*_I2 = 3.49 (part (d)).
11. Fig. noise (Proposition IV.1): point-estimate masking violates on 2.1-5.0% of decisions; the robust gate has no violations, but in front of the exact-state policy it collapses throughput (46 to 30 deliveries at 0.5 m, under 2 at 1.5 m or more). New finding: planning with the robust admissible sets as well keeps zero violations, no overrides and 41-45 deliveries. This is the planner-versus-gate argument of Theorem V.2 applied to perception.
12. Table IV (Theorem IV.1): the validator rejects an unknown field, an ungrounded unit and an obligation. Under field bounds alone, the checks raise a false conflict for the doorway rule (a boxed-in robot); adding the true invariant "some neighbor is free" removes it, and adding "the worker never comes near the doorway" also clears Example IV.1's conflict, which has no empty state in this model. A genuine conflict (108 empty states) is flagged at every level. The 6.5 ft paraphrase is shown to be strictly weaker than "2 m", with witness d_h in (1.98, 2]. A full report takes at most 40 ms.
13. Fig. Q-learning (Algorithm 4), 2 million training decisions, exploring starts, 3 seeds: masked Q-learning executes no excluded action during training and its greedy policy reaches 5.59 (94% of V_I*); penalized learning (lambda = 1) executes excluded actions on 4.8% of training decisions and its final greedy policy still violates (C = 0.91); unconstrained learning on 23%.
14. Discussion: "Absence of empirical evaluation" replaced by "Scope of the evaluation" (simulation only, one worker, known model; parser accuracy not evaluated).
15. Abstract: one sentence summarizing the simulation findings.
16. .gitignore: figures/*.pdf is now tracked (all other PDFs stay ignored); Python caches are ignored.
17. Abstract claim checked against the data: robust planning costs 3-11% of throughput, so the abstract says "at most 11%".

Note: the paper is now 20 pages (16 before), and it builds with no errors, warnings or overfull boxes.

2026-11-24 - Phase 3 notes: how the results were obtained and what they mean

The full per-experiment explanation, with tables, is in sim/README.md ("Results and what they mean"). Key points:

1. Every number in Section VIII is exact (finite model solved to machine precision) or a Monte Carlo average with a fixed seed. A full rerun (python sim/run_all.py, about 5 minutes) reproduced every number in the paper exactly. Only timings depend on the machine.
2. Layout choice. The first layout gave a runtime-only gap of 0.015, because distance ignores shelving and the short perimeter was also within 2 m of the worker, so the rule never changed the route. The final layout keeps the perimeter's long legs 2.5 m from the aisle and lets fast moves cover 3 cells, so the rule does affect routing. Consequence: every gap reported is instance dependent; on floors where the rule rarely binds the runtime gate loses little (Theorem V.6(b), confirmed by the doorway rule). This is stated in the paper's Threats to Validity.
3. Worker behavior. p_stay = 0.9 (pickers mostly stand at a shelf). The runtime-only gap grows with p_stay, from 0.4% at 0 to 20.1% at 0.98 (Fig. 3).
4. Penalty threshold. The proven threshold (202) is sufficient but very loose; the actual smallest exact penalty here is about 1.44, and it cannot be known without solving the problem.
5. Warm start after a tightening update saved only 11% of iterations here; its real value is that every intermediate value function is a certified upper bound. The paper says so plainly.
6. Perception noise (the main new finding). The robust gate alone is always compliant but throughput collapses (46 to under 2 deliveries per 1000 decisions) because the planner, unaware of the uncertainty, keeps proposing a route the gate rejects. Planning with the robust admissible sets as well keeps zero violations and 41-45 deliveries. This extends the paper's planner-versus-gate argument to perception and is a strong selling point.
7. Static checks. Under weak domain invariants they raise false conflicts (a boxed-in robot); true invariants from the map remove them, while a genuine conflict is flagged at every level. The checks also caught that "closer than 6.5 ft" (1.98 m) is not the same as "within 2 m".
8. Q-learning tuning. Episodes that all start at the pick station did not converge within 2 million steps (with zero or optimistic Q initialization). Exploring starts (50-decision episodes from uniformly random states) fixed this; masked Q-learning then reached 94% of the optimum with zero violations during training.
9. LLM parser study: not done. Is it a must? Not for correctness: every claim in the paper is conditional on A3 (specification correctness), and the paper states that the parser is not evaluated. It is a should-do for a strong journal submission, because the language front end is half of the contribution and reviewers will likely ask how often the validator and static checks catch parser errors. A small study (about 50-100 gold-labelled instructions with clean, ambiguous, unit-varied and perturbed phrasings, one or two LLMs) would be enough. Kept on the pending list.

2026-11-24 - Phase 4: discussion, references and formatting

1. One shared counter per section for all numbered statements (theorem, definition, proposition, corollary, lemma, remark, example), so that "Theorem V.1" and "Proposition V.1" can no longer both exist. All cross-references use labels, so the paper is consistent. Renumbering of the main results:
   Definition ICMDP III.1, Example III.2 (robot), Definitions III.3 (global feasibility) and III.6 (forward feasibility), Proposition III.7 (enforcement by construction), Lemma III.8 (contraction);
   Lemma IV.2 (compiler algebra), Definition IV.3 (static checks), Theorem IV.4 (compile-time certification), Example IV.5 (conflicting instructions), Proposition IV.6 (robust enforcement);
   Theorem V.1 (penalty), Proposition V.2 (zero-budget CMDP), Proposition V.4 (full support), Example V.5 (runtime only), Theorem V.6 (runtime-only gap);
   Definition VI.1 (latencies), Theorem VI.2 (versioned updates).
   Earlier change-log entries keep the old numbers; sim/README.md and the code docstrings use the new ones.
2. Table II (RLHF / CMDP / ICMDP comparison) removed; it overlapped Table I and Section V. Its content is now in the text of the new Discussion. The baselines table is now Table II and the static-checks table Table III.
3. Discussion rewritten (Section IX):
   A What the Results Show: one argument from several directions (penalty, CMDP, runtime gate, perception), and the compiled rule as a checkable object;
   B Deployment Considerations for Robots: placement of the gate in deterministic control software (complements, does not replace, existing safety functions), certified perception bounds, invariants and witnesses, updates and audit;
   C Threats to Validity: one instance chosen so the rule binds, gaps are instance dependent, hardware-dependent timings, no physical robot, parser not evaluated;
   D Limitations: interpretation, expressiveness, partial observability, availability during updates (condensed);
   E Future Directions: parser evaluation, chance-constrained admissibility, temporal language, continuous actions and function approximation.
4. Redundancy cuts:
   Section VII-B: the "Empty admissible sets", "Changing constraints" and "Parser errors" paragraphs (each repeated Section III, VI or IV-D) replaced by one "Failure modes" paragraph with pointers;
   Section VII-A: policy iteration shortened to two sentences;
   Section VI-B Update Protocol: condensed, since Algorithm 1 now states the steps;
   Section II "Positioning of this work": shortened to the point Table I makes.
5. Preliminaries: the sentence saying robust admissibility under partial observability is future work was out of date; it now points to Section IV-E and leaves only general beliefs to future work.
6. Conclusion: one sentence on the simulation results.
7. References verified against arXiv, ACL Anthology, NeurIPS proceedings, PMLR, Crossref and PubMed:
   all 24 cited entries checked for authors, title, venue, year and pages;
   removed 4 unused entries (yao2023tot, vaswani2017, levyehudi2023, papadimitriou1987complexity);
   Zwerdling: "Anaby Tavor" corrected to "Anaby-Tavor";
   SafeVLA: author "Josef Dai" corrected to "Juntao Dai" (as in the NeurIPS proceedings); title braces so "SafeVLA" keeps its capitals;
   Wang (Learning to Ask): pages corrected to 21784-21795 (Crossref and the Anthology BibTeX agree);
   A-LAMP: added that it is a NeurIPS 2025 workshop paper;
   Frank-Wolfe, PCA-PR-Seq2Seq-Adam-LSTM and Bayesian protected from lowercasing;
   removed all url fields (IEEEtran printed a two-line "[Online]. Available" note for each; every entry is still identified by DOI, proceedings volume or arXiv number).
   Citation support: for the recent papers (Zwerdling, Wang, SafeVLA, Huang, A-LAMP, Chua, Winston) the claims made in the paper were checked against their abstracts and found consistent; the classic references (Puterman, Sutton and Barto, Altman, Achiam, Garcia, Kaelbling, Christiano, Leike) were not re-read.
8. Repo housekeeping: README.md rewritten (contents, build, reproduce; the pasted shell commands removed); stray pdflatex*.fls files deleted.
9. sim/README.md: new "Results and what they mean" section, one subsection per experiment, plus "Why this layout" and "Not covered"; statement numbers updated.

Note: the paper is 20 pages; page 20 holds only references [15]-[24]. Removing about half a column (for example the off-topic intro paragraph, pending item 2) would bring it to 19 pages. It builds with no errors, warnings or overfull boxes.

2026-11-24 - Phase 5: critical correctness review, simulator sensitivity, selling points

Every proof, equation and claim was re-checked against the theorems and the simulation data. Proofs re-derived: Lemma III.8, Lemma IV.2, Theorem IV.4 (soundness, exactness, coNP reductions), Proposition IV.6, Theorem V.1 (including the threshold algebra), Propositions V.2 and V.4, Theorem V.6 (including the gap computation (gamma Delta - delta)/(1-gamma)), Theorem VI.2 (including the greedy-policy bound), Example V.5 arithmetic, unit conversions. All proofs hold. The following were wrong or overstated and are now fixed.

Correctness fixes
1. Penalty threshold stated as necessary. The abstract and contribution (3) said a penalty reproduces the rule "only above" Delta/(1-gamma); the remark after Theorem V.1 said the penalty "must exceed 100". Theorem V.1(a) proves the threshold is sufficient, not necessary (our data: lambda = 1.44 already works). Now: no fixed finite penalty works on every instance (part (b)); a penalty above the threshold always works (part (a)); a smaller one may work on a given instance, but finding it requires solving the problem.
2. Algorithm 3 (value iteration) returned the policy greedy for the previous iterate V_(k-1). With the stated stopping rule, the epsilon-optimality guarantee (Puterman) holds for the policy greedy for V_k; for V_(k-1) the loss can be up to epsilon/(1-gamma). The final step now does one backup of V_k. (The simulator code was already correct.)
3. Runtime-only gap: "can lose a fraction gamma" (abstract, contribution (3)) and "otherwise the loss is not controlled: it can reach" (after Theorem V.6). The theorem shows the loss can come arbitrarily close to gamma Delta/(1-gamma), on some instances, when the rule binds. Wording now says "nearly" and "when it does bind, ... can come arbitrarily close".
4. Conclusion said the rule must be compiled "rather than ... a zero-budget cost". Proposition V.2 shows the zero-budget CMDP is exact; only full-support policies fail it (Proposition V.4). Now: "what is lost when the rule is approximated by a penalty, imposed as a zero-budget cost on full-support policies, or applied by a runtime gate alone".
5. Abstract: "no full-support policy satisfies the zero-budget constraint" lacked the condition "when an excluded action is reachable" (Proposition V.4 needs it). Added.
6. Abstract: compliance with the active rule was made conditional on "correct specification". Proposition III.7 needs only A1 and A5 for compliance with the compiled rule; A3 is needed only for compliance with the user's intent. Reworded.
7. Introduction: "bounds violations only in expectation" is false for a zero budget (Proposition V.2 gives almost-sure compliance). Now "unless the budget is zero".
8. Proposition IV.6(c): the hypothesis now says each field's range must contain that field's value at every state in the estimate (needed for soundness); the linear-time claim is now stated for interval ranges only (for finite value sets, the cost also grows with the set size). Proof updated.

Overclaims and imprecision fixed
9. Section VI-C said re-optimization after an update "is cheap". The data shows warm start saved only 11% of iterations. Now states what carries over (old policy stays compliant after loosening; certified upper bounds after tightening) and that savings depend on the distance between old and new optima.
10. Section VIII: the 1.9 ms activation time covers validation, compilation, the feasibility check and the tightening classification, not "the static checks" in full; and it excludes the parser. Corrected.
11. Section VIII: penalty result now says "at every grid value from lambda = 1.44 on" (it is a grid search).
12. Section VIII: the robust-planning baseline is now described exactly (robust set of the radius-e ball around the worker's cell in each model state); "no overrides" qualified as "in our runs"; the noise caption says the ball uses Manhattan distance.
13. Discussion: "ICMDP uses ... shielding" changed to "builds on action masking and shielding-style runtime intervention"; "activation took milliseconds" now says "apart from the LLM call".
14. Section IV-C: "SAT and SMT solvers decide them quickly" now backed by our own timing (exhaustive search takes milliseconds, Section VIII).
15. Section VII-B: Theorem IV.4 "can certify" A4 (it may also return a conservative false alarm).
16. Section V-B: the asymptotic-feasibility remark is restricted to the full-support parameterization it concerns.

Low-value items removed or tightened
17. Removed the trivial "Reduction to MDP" remark.
18. Section IV-E: removed the vague suggestion to "repeat the static checks with intervals"; replaced by the actual lesson (the planner must use the robust sets too, Section VIII).
19. Punctuation after the masked-policy equation.

References re-checked for content
20. Table I characterizations of Chua et al. (CMDP, adaptation to changing constraints, no runtime gate) and Winston et al. (natural-language policies to SMT, runtime interception, constraints over observable state and tool arguments) checked against their abstracts: correct.

Simulator and selling points
21. New experiment E8 (sim/sensitivity.py, registered in run_all.py, about 30 s): the main effects on six variant instances (longer floor, shallower shelves, gamma 0.9 and 0.98, fast moves of 2 cells, moving worker). Every effect keeps its direction; sizes vary (runtime-only gap 1.8% to 15.8%; smallest exact penalty 0.6 to 2.1 against thresholds 101 to 505). Added to Threats to Validity and to sim/README.md.
22. Introduction: new contribution item (6), the simulation study and its main finding (under uncertain perception the planner must also see the robust sets). Roadmap sentence updated.
23. Section IV-E now states the planner-side remedy for perception uncertainty, which is the strongest new selling point.
24. Full run time is now about 6 minutes (paper footnote and READMEs updated).

Note: the paper is 20 pages and builds with no errors, warnings or overfull boxes.

2026-11-24 - Phase 6: external review (Codex), addressed

An external review (verdict: major revision before submission) was checked point by point against the paper and the code. Its findings were correct; all were addressed except those noted at the end. Route chosen for the language front end: the narrower submission (the parser is described as a proposed front end and the evaluation as covering the formal-rule lifecycle downstream of it); the parser study stays on the pending list.

Paper-implementation mismatches (code fixed)
1. Empty admissible set. The simulator's gate returned Wait whenever the admissible set was empty, even if Wait was itself excluded (the review reproduced this with a rule prohibiting every action). Now the gate returns no action and the rollout ends the episode in the external hold, as Section III specifies. The fallback never occurred in any reported experiment (every fallback_rate is zero; E4 now records zero holds), so no reported number changes. The paper says this in VIII-A.
2. Validator contract. An omitted condition used to default to TOP (an unconditional prohibition), an empty specification was accepted, and a nonnumeric value with a unit raised a plain ValueError instead of ValidationError. Now an omitted condition and an empty specification are rejected, a nonnumeric or Boolean value for a real field is rejected, and any other malformed input becomes ValidationError. Three malformed instructions were added to the E6 set (omitted condition, "a couple" of meters, empty output); the validator rejects all six malformed outputs. The paper's validation paragraph (IV-B) and Table III now state this contract.
3. Penalty-learning claim. The paper said penalties leak excluded actions during learning "even when the optimum is compliant", but E7 used lambda = 1, whose optimum violates the rule. E7 now also runs lambda = 10, whose exact optimum is verified (and recorded) to take no excluded action in any state. Result: its final greedy policy is compliant (5.56), yet exploration still executes excluded actions on 2.1% of training decisions in every seed; masked learning executes none. The claim is now supported by the experiment actually run.
4. Penalty sweep wording. 1.44 is now described as the first grid value whose penalized optimum takes no excluded action, both from rho and in every state (E2 now computes the all-states criterion too; both criteria agree, also in every E8 variant). The exact threshold lies in (1.04, 1.44]; a grid search does not locate it.
5. Update experiment. Described as a controlled demonstration of a rule change: versions and policies are prepared in advance and switched at fixed times, with a fixed 40-decision delay. Concurrency, the instruction-arrival hold and LLM latency are not simulated. The Discussion no longer implies the hold was implemented or timed.
6. Algorithm 1. A satisfying assignment of the infeasibility formula is now reported as a potential conflict under the declared invariant (review or refine the invariant), not as a real state.

Formal statements tightened
7. Proposition V.4 (full support) now assumes gamma in (0,1); the proof relies on gamma^t > 0.
8. Algorithm 3 now requires gamma in (0,1) (the stopping rule divides by gamma), with a note on gamma = 0.
9. Theorem IV.4(c): the input model is spelled out (the formula including iota and alpha; field domains as Booleans, explicit finite enumerations or rational intervals; constants in binary). The text after the theorem now separates sound certification (unsatisfiable formula), exact diagnosis (satisfying assignment is a state only under surjectivity), and forward feasibility (needs a transition model).
10. Theorem V.6 scope: the text now says the theorem concerns the defined repair rule (best admissible action by unconstrained Q); guards with lookahead, replanning after intervention, or a safety game are not covered.
11. Theorem V.6(b) prose: the harmless condition is global; if the unconstrained optimal rule is admissible only on the states it reaches from rho, the values from rho coincide only when the gate breaks ties in its favor.
12. Example III.2: the rule is evaluated at decision boundaries; it is not a continuous-time separation or collision-avoidance guarantee.

Positioning and related work
13. Added CaStL (Guo, Kingston, Kavraki, ICRA 2025), SELP (Wu et al., ICRA 2025) and Safety Chip (Yang, Raman, Shah, Tellex, ICRA 2024), each checked against its abstract: a new related-work paragraph, three new rows in Table I, and a mention in the Introduction.
14. Positioning paragraph: novelty is claimed for the combination only; the comparison is a targeted reading, not an exhaustive novelty search; the statewise grammar is less expressive than the LTL used by SELP and Safety Chip.

Flow
15. Abstract rewritten around the shared-rule architecture; it now says the language front end is not evaluated and that the simulation starts from hand-written structured specifications; fewer theorem details.
16. Contribution list reduced from six items to five, each mapped to its evidence; inherited dynamic-programming properties and algorithms are marked as not new.
17. Evaluation intro separates results that check theorems numerically (they verify the implementation, not the theory) from instance-specific measurements; "zero violations" in rollouts means zero observed.
18. Conclusion rewritten: specific simulated findings instead of "confirms each effect"; semantic correctness, real parser, real perception and physical deployment named as open.

Experiments and reproducibility
19. CMDP timing: medians of five runs; the LP time is the HiGHS call only, the VI time is all of Algorithm 3 at eps = 1e-6 (1.55 s against 0.09 s); stated as one instance and one implementation.
20. Perception experiment: caveats added (the certified set contains the true cell by construction; robust planning is a heuristic, not a belief-state solution).
21. E7 now uses five seeds (was three); the paper calls them a first illustration.
22. Threats to Validity: variations of one hand-designed model; the 20% loss and 11% throughput cost are instance-specific; five seeds for learning.
23. Environment: the floor is described as a 15 x 12 interior inside a border of wall cells (the layout array is 17 x 14).
24. Reproducibility: run_all.py writes results/environment.json (Python, package versions, machine, git revision); requirements.txt pins NumPy 2.2.6, SciPy 1.14.1, Matplotlib 3.9.1; sim/README.md records the hardware and warns that a run overwrites the supplied results. Full run now about 11 minutes (paper footnote and both READMEs updated).

Build
25. Duplicate PDF destination warnings (figure.N, table.N) fixed by loading hyperref after the algorithm packages. The build has no errors, warnings or overfull boxes.
26. Low-value text tightened to offset the additions: the Unreachable-states remark removed; the cumulative-versus-statewise paragraph, the Dzeparoska sentence, the intro related-work paragraph, Discussion paragraphs (perception, invariants, second lesson, limitations) and Future Directions shortened.

Not done (left for the authors)
27. The paper is now 21 pages (the 21st holds about a quarter column of references). Removing the off-topic intro paragraph (Pending 2) brings it back to 20 pages exactly (checked in a scratch build).
28. Parser study (Pending 1) and the compact running example threaded through all sections suggested by the review were not added; the latter would cost space.
29. Layout: Table I left a large blank area on page 3. Two causes: an explicit FloatBarrier after Table I, and the package option placeins[section], which inserts a hidden float barrier at every section start, so Section III could not begin until Table I was placed. Both removed (the placeins package is no longer loaded). Page 3 is now full, Table I sits at the top of page 4, every page checked visually for gaps, and the paper is 20 pages (with the off-topic intro paragraph still in). Rule kept from now on: no forced float barriers or page breaks that leave blank space.

2026-11-24 - Phase 7: length review and novelty framing

Text proposed for removal is now colored in main.tex, so the authors can read the paper with the cuts in view and decide. Red marks were added by a Codex review; orange marks by a Claude review. Each mark has a LaTeX comment before it starting with REVIEW CUT (red) or REVIEW ORANGE (orange) that gives the reason. Nothing has been deleted.

1. Codex red marks reviewed (16). Each now carries a [Claude: ...] verdict in its comment. Agreed: off-topic intro paragraph (Pending 2), roadmap sentence, policy-versus-transition clarification, Remark "Simple sufficient condition", proof of the inherited contraction lemma (replace by a citation to Puterman), duplicated compiler explanation, penalty arithmetic example, policy iteration paragraph, timescale summary, failure-modes paragraph, LP-versus-VI timing, loosening iteration count, "second lesson" paragraph, "Updates and audit" paragraph.
2. Agreed with conditions: Algorithm 3 (value iteration) can go, but three references to it must be reworded (Algorithm 1 last line, Section VII-A text, method (v) in Section VIII). Cutting the LP timing also requires cutting the clause "and in our implementation was solved more slowly than masked value iteration" in the Discussion.
3. Disagreed: Algorithm 4 (masked Q-learning). Keep it; it is the object of the learning experiment and makes the claim that masking keeps exploration inside the rule concrete. Cut it only if a venue page limit forces it.
4. New orange marks (33), by type.
   Repeats: the intro sentence that the instruction has not changed (repeated in Section VI-A); the novelty disclaimer at the start of the Positioning paragraph (repeats the Introduction); the forward pointer to Section V at its end; the state-augmentation paragraph after Definition III.1; the sentence restating Eq. (5); the third statement that the rule restricts and the reward chooses; the vacuous pointer on reachability-restricted feasibility; the paragraph on nonempty continuation; the last sentence of the contraction lemma; the validator sentences repeated at the end of the validation paragraph; the robot compiler equation and its following paragraph (instantiates earlier equations); the audit-trace sentences and the adversarial-input paragraph in Section IV-C (the specification-versus-enforcement point is stated four times); the belief-state sentence at the end of Section IV-D; the penalty intuition at the start of Section V-A (near-verbatim from the Introduction); the remark on occupancy-relative support and the paragraph after it; the prose paragraph before Example V.5 and the example's last sentence; the initial-activation sentence and the two paragraphs after the wet-floor rule in Section VI-A; the continuity-policy sentence and the closing wet-floor sentence of the update protocol; the complexity paragraph (with the red cuts, Section VII-B empties and can be removed); the worst-case sentence in the penalty results; the RLHF sentence and the positioning recap in the Discussion; the "Perception and invariants" paragraph; the first Limitations paragraph.
   Tangents: textbook attribution of MDPs and RL (drops sutton2018); the network-management work of Dzeparoska et al. (drops dzeparoska2024policy); parameterized actions and tool-call arguments in Section IV-B; intent-conditioned policies in Section VI-A; the elementary sentence on what expectations average over.
5. Effect, measured in a scratch build with all agreed cuts applied (all orange and red except Algorithm 4): 20 pages become 17, about 2,400 fewer words. The cut version builds without errors; the three Algorithm 3 references would need rewording.
6. To apply a decision: delete the marked block and its comment, or, to keep it, remove only the color wrapper and comment. The xcolor package can be dropped once all marks are resolved.

Phase 7 applied (same day)
7. All agreed cuts applied: every orange block (33) and every red block except two. Kept: the off-topic intro paragraph, still marked red for the decision with Subhabrata (Pending 2); and Algorithm 4 (masked Q-learning), now Algorithm 3, kept unmarked. Review comments and colors removed for everything that was resolved.
8. Follow-up edits required by the cuts. Algorithm 3 (value iteration) removed: Algorithm 1 and method (v) now refer to value iteration, Eq. (21); Section VII states the stopping rule and its epsilon-optimality (gamma in (0,1)) in one sentence with a citation to Puterman. The contraction lemma now cites Puterman instead of giving the proof. The Discussion clause on solver speed was removed together with the LP timing. Section VII-B (Computational Cost and Failure Modes) was empty and is removed; Section VII is now one unit without subsections. The audit sentence in Section IV-C now says the trace verifies compliance with the compiled rule, not its interpretation; prompt injection is mentioned in the trust-boundary paragraph in place of the removed adversarial paragraph. The Deployment subsection keeps only the gate-placement text.
9. Novelty versus inheritance made explicit. (a) Abstract: restricted action sets, action masking and runtime shielding are named as inherited before the contribution is stated. (b) Introduction: the paragraph before the contributions now says that none of the mechanisms is new in isolation, names what is new (one validated rule shared by planner, gate, static checks and versioned updates), states that no compared system combines these, and points to the two tables; the contribution items are reworded around what is added (for example, the validator rejects rather than guesses; the static checks return a witness for the user). (c) Positioning paragraph rewritten from Table I: language-based systems place the restriction either in planning (Chua et al., A-LAMP, CaStL, SELP) or at execution (Winston et al., Zwerdling et al., Safety Chip); only Chua et al. treat changed constraints, by adaptation; shielding has both but no language front end. (d) New Table II, "What the paper inherits and what it adds", one row per element: Bellman equation and value iteration (inherited, nothing added), masked learning, runtime gate, language front end, static checks, robust gate, penalty and CMDP results, runtime-only gate, rule updates. Each row names the inherited source with citation and the addition. The runtime-only row says the loss "can approach" gamma Delta/(1-gamma), since Theorem V.5(c) is a lower-bound construction, not an upper bound. (e) Section VII opens by stating that its methods are inherited and claim no new algorithm, and that what ICMDP adds is the source of the mask. (f) Discussion: the recap ends by saying that none of the effects needed a new solver; they follow from which components see the rule.
10. Renumbering caused by the cuts: Proposition III.7 is now III.5, Lemma III.8 is III.6, Example V.5 is V.4, Theorem V.6 is V.5, masked Q-learning is Algorithm 3, the baselines table is Table III and the static-checks table is Table IV. Updated in sim/README.md, sim/experiments.py, sim/icmdp/solvers.py, sim/sensitivity.py and the figure legend in sim/plots.py ("masked (Alg. 3)"); figures regenerated from the stored results (no rerun). sim/README.md notes that the LP timing it reports is no longer in the paper. Statement numbers in older change-log entries refer to the numbering at that time.
11. The bibliography entries sutton2018 and dzeparoska2024policy are no longer cited and do not appear in the reference list; they remain in references.bib.
12. Result: 18 pages (was 20), with Table II added; the 18th page holds about 200 words of references. Removing the off-topic paragraph would likely give 17. Build has no errors, warnings or overfull boxes; pages checked visually for gaps.

2026-11-28 - Phase 8: second critical review (Claude and Codex), model-centered revision

Backup of the pre-Phase 8 state in backups/2026-11-28_pre-phase8/ (not tracked). Local commits on bss-paper-review: b0850e4 (pre-Phase 8 baseline), d054758 (Phase 8 simulation source, which generated every reported number; recorded in sim/results/environment.json with no uncommitted source changes), then the regenerated results and figures, then the paper text.

Framing
1. Model-centered framing agreed: ICMDP makes three objects explicit (operational availability, the compiled instruction rule, and the rule version governing each decision). The paper had not drifted from v1's goal (v1 already called the architecture the principal contribution), but successive reviews had made the abstract and introduction defensive; the disclaimers are now kept in Table II and the Positioning paragraph only.
2. Abstract rewritten, 199 words (T-ASE limit 200). The runtime-gate result is reported as 11.8% on the default instance; 20.1% is described as the most stationary worker setting tested.
3. Note to Practitioners added (T-ASE requirement, 175 words). Remove it if another venue is chosen.
4. Introduction: off-topic paragraph (three co-author citations) removed, settling former Pending 2; the bib entries stay in references.bib but are no longer cited. The "none of the mechanisms is new" paragraph replaced by a positive statement of what the model separates; contribution list rewritten (exact characterizations; version-tagged replanning; end-to-end lifecycle experiment).
5. Table II retitled "What each part of the paper builds on and what it adds"; the Bellman row ("Nothing") removed; penalty, runtime-gate and update rows state the new sharp results.
6. IEEE front matter: standard author line with affiliations in thanks footnotes, plain title, IEEEPARstart.

Theory
7. Theorem V.1 rewritten as "Critical penalty and silent relaxation". New Eq. for the critical penalty lambda_I* = max over excluded available pairs of [Q_I*(s,a) - V_I*(s)]^+ (proposed by Codex). (a) Exact threshold: above it every optimal stationary penalized policy is admissible and V_lambda* = V_I*; at it an excluded action may tie; below it no optimal policy is admissible. (b) Worst case: lambda_I* <= Delta/(1-gamma), with equality on a two-action instance, so the old sufficient threshold is exact in the worst case; the old part (b), which let rewards grow with lambda, is gone. Text no longer says the penalty requires solving the ICMDP; a sufficient penalty needs only Delta and gamma.
8. Theorem V.5(c) now sharp: a new upper bound V_I* - V_gate <= gamma Delta/(1-gamma) in every state for every maximizer, with the old construction as the matching lower bound (supremum, not attained).
9. Theorem VI.2(a): compliance holds from t_e until the next version's enforcement time. (d): for tightening updates the stale repair loses at most gamma Delta/(1-gamma), and the bound is the supremum.
10. Theorem IV.4: hardness of the restrictiveness check now uses the nonempty specification {prohibit(a, not TOP)} (the validator rejects empty specifications); part (a) says "at a state where that action is available" instead of "in the current state".
11. Update protocol: replanning jobs are tagged with their version and installed only while that version is active (also in Algorithm 1); the channel must be authenticated; the hold is a controller behavior outside the modeled actions and must be acceptable everywhere (doorway example).

Code and experiments
12. runtime.py: audit records keep active version, proposal version, estimate, admissible set, proposal, gate output, executed action and reason; a Wait substituted for a blocked move must pass the active gate, otherwise the system holds. New audit_compliant check.
13. New icmdp/activation.py and experiment E9 (end-to-end activation, 300 rollouts each). A: wet-floor tightening at decision 200, enforced from the next decision; 0 violations with the gate, 30.9% without it during the 40-decision replanning interval; stale policy exact value 1.25 against 4.29 at the states reached at the switch (-0.56 against 3.49 from rho). B: validator rejection, then static-conflict rejection, then a valid clarification; 41 hold decisions, no action under an unvalidated instruction. C: out-of-order planner results; the versioned store discards the late result (46.3 deliveries per 1000) while a naive store installs it (31.4). Audit-verified compliance in every run. Activation median 26 to 43 ms without the LLM. New Table IV (the static-checks table is now Table V) and new Figure 4(b).
14. E1: the CMDP occupancy policy is deterministic in every state; its argmax rule is used for both the exact evaluation and the rollouts (numbers unchanged).
15. E2 and E8: exact critical penalty, checked just below and above. Default 1.2586 (one excluded state just below, none just above), 160 times below the 202 bound; across E8 variants 0.49 to 1.72 against 101 to 505.
16. E5: blocked-move rate reported (3.1 to 4.0% for the point-estimate mask). Zero overrides of the robust surrogate planner are stated as a consequence of construction; the claim is narrowed to throughput recovery on this instance (41 to 45 against under 2), with shielding under partial observability named as the principled comparison.
17. run_all.py records the source revision and a source-only dirty flag. All other numbers reproduce exactly. Full run about 12 to 20 minutes.

Related work (each checked against its proceedings page)
18. Added Yang et al. NeurIPS 2021 and Lou et al. AAMAS 2024 (text plus a Table I row), Jansen et al. CONCUR 2020, Carr et al. AAAI 2023, Zhao et al. IJCAI 2023, Ren et al. (KnowNo) CoRL 2023, Liu et al. (Lang2LTL) CoRL 2023, Cosler et al. (nl2spec) CAV 2023, Stooke et al. ICML 2020.

Result
19a. Theory-versus-results check (sim/check_theory.py, new): every statement verified state by state on the instance, all OK. Theorem V.1(a): 86 excluded states at lambda*/2, none just above lambda*, V_lambda = V_I* to 1e-13 above it. V.2: LP value equals V_I*(rho). V.4: a uniform full-support policy has discounted cost 1.73 > 0. V.5: V_gate <= V_I* in every state; largest state loss 4.58 (default), 9.73 (p_stay 0.98), all far below 192; the proof's intermediate inequality holds in every state. Lemma IV.2(c) and Theorem IV.4: wet <= prox gives nested masks and ordered values; "closer than 6.5 ft" is strictly weaker on the model. VI.2(b): the wet-floor policy is never overridden after loosening. VI.2(c): warm iterates stay above V*_new; greedy losses (2.85, 3e-3, 0 at k = 5, 20, 60) are within the bound. VI.2(d): largest stale loss 10.73 within the bound. Static checks agree with the model's empty-state counts.
19b. Fixes from the check: Fig. 2 caption cited the 202 threshold as Theorem V.1(a); it is part (b). Fig. 2 now also marks lambda* (solid line). The runtime-gate results now state that the largest state loss (4.58) is far below the worst case 192, as the penalty paragraph already does for lambda*.
19. 19 pages (was 18). Build has no errors, undefined references or overfull boxes; pages checked visually for gaps.

2026-11-28 - Phase 9: public code repository, parser study harness, obvious cuts

Code repository
1. New standalone repository prepared at ../intent-constrained-mdp (to be published as github.com/b630-s/intent-constrained-mdp): code at the root, results/ and figures/, README written for readers of the paper, MIT LICENSE (copyright the three authors), CITATION.cff, requirements with pinned versions. Commits use the GitHub no-reply e-mail and carry no tool attribution: 5abb43c (code), 937d816 (results and figures generated from 5abb43c; environment.json records it with no uncommitted changes). Every reported number from the clean run is identical to the paper's (timings excluded).
2. Code cleaned for publication: references to paper statement numbers (which had already gone stale after renumbering) replaced by the names of the results; check_theory.py rewritten (one check per line, OK/FAIL, exit code = number of failures); the E6 combinations factored into experiments.static_combinations().
3. The paper repo's sim/ now mirrors the public repository, and figures/ holds copies of its figures (sim/figures/ is ignored). The paper cites the code (new reference icmdp2026code) and its footnote gives the URL, revision 5abb43c, and the run and check commands.

Parser study (E10), harness ready, not yet run
4. icmdp/parser_set.py: 50 gold-labelled instructions in six categories (10 clean, 12 paraphrase, 8 compound, 8 ambiguous, 8 outside the schema, 4 injection). Expressible items list every acceptable specification (for example "within" as <= or <); the others are labelled REJECT.
5. icmdp/parser.py: the parser prompt is generated from the grounding context; output is a rule or a clarifying question; the prompt names no test phrases. Model claude-opus-5-5 at effort medium, 3 repeats, server-side fallback enabled.
6. parser_study.py: run (records raw outputs, resumable) and evaluate (offline; validator, compiler, two-way restrictiveness order against gold, state-level disagreement, static-check flags; outcomes correct, over-restrictive, under-restrictive, wrong, appropriate clarification or rejection, unneeded clarification, false rejection, unexpressible instruction accepted). The gold self-test passes. Running it needs an Anthropic API key, which this machine does not have.

Bibliography
7. Removed the five uncited entries (sutton2018, dzeparoska2024policy, Das2025PowerOutage, Khan2024Tomato, Halder2025Landslide).

Cuts and presentation (pages 19 to 17)
8. Fig. 1 redrawn at single-column width (was full width): it now shows the trust boundary, the static checks, the versioned rule store with hold, the clarify/conflict path, and version-tagged replanning, which the old figure did not.
9. Algorithm 3 (masked Q-learning) removed; two sentences in the new Section III-C describe the two masked steps. Algorithms 1 and 2 kept (Algorithm 1 is now exercised by E9).
10. Section VII (Solution Methods) folded into Section III-C; Preliminaries compressed to notation plus the CMDP problem; Section IV-C condensed (error directions, specification versus enforcement correctness, trust boundary); Proposition V.2 reuses C_I from Section V-A; Section VI-A shortened (dynamic-intent taxonomy and the latency equation that held by definition); the paragraph after Theorem VI.2 that restated its parts reduced to what it adds; the duplicated positioning sentences at the end of the robot-planning paragraph removed; Deployment Considerations merged into Limitations; the parser-not-evaluated caveat stated once in Threats to Validity; Conclusion no longer repeats numbers given in the Discussion. Table II row on robust gate no longer says "must".
11. Kept: Example V.4 and the proof construction of Theorem V.5(c) (the proof needs the parametrized version), Table II (carries the what-is-new argument).

2026-11-28 - Phase 9 (continued): repository published, parser study run

1. Code repository published: github.com/b630-s/intent-constrained-mdp (public). Created with the GitHub CLI after the user logged in; .env is ignored and not on GitHub (.env.example lists the variables). Commits carry the no-reply e-mail and no attribution.
2. Parser study run with gpt-6.1-terra (OpenAI), reasoning effort medium, 3 calls per instruction, 150 calls, about 89k input and 12k output tokens. No Anthropic key was available, so Claude was not run. Outputs committed (results/parser_outputs.jsonl, e10_parser.json; code revision 614e172).
3. Results: 87 correct rules (every rule produced was equivalent to a gold reading), 57 appropriate clarifications (all ambiguous and all out-of-schema items, 3 of 4 injection items), 6 unnecessary clarifications (c04 and p08, both about the fire-exit doorway: the schema calls the zone "doorway" without saying it is the fire exit), 0 wrong or over/under-restrictive rules, 0 malformed outputs, identical outcome in all 3 calls for every item. The gold labels were not changed after the run.
4. Paper: new Table VI and results paragraph; abstract (200 words), contribution (5), evaluation setup, Section IV-C sentence restored, Threats (one model, author-written instructions), Future Directions, Conclusion and Note to Practitioners updated; footnote names revision 5abb43c for the simulation and 614e172 for the parser study. Paper is 18 pages; page 18 holds the last quarter column of references.
5. The OpenAI key used was exposed in the conversation via an IDE selection; the user chose to use it. It should be rotated.

2026-11-28 - Note to Practitioners removed

1. Dropped for now; every point is covered in the body (trust model in IV-C and Fig. 1, deterministic gate in Limitations, why the planner must see the rule in Section V, stale-plan protection in the update protocol, scope in Threats). Restore it if the venue is IEEE T-ASE, which requires one. Removed LaTeX, verbatim:

{\renewcommand{\abstractname}{Note to Practitioners}
\begin{abstract}
Robots and software agents that take instructions from people need a way to
turn ``never do this when\ldots'' into behavior that is guaranteed, auditable,
and still efficient. This paper shows how to do so without trusting the
language model: the model only proposes a structured rule, which is
type-checked, checked for conflicts with the robot's capabilities and with
the previous rule, and then compiled into one function that both the planner
and a small runtime gate evaluate. The gate is deterministic and can run
inside existing control software; it guarantees that no executed action
violates the active rule, given correct state information. The planner must
see the same rule, because a gate that only corrects an unaware planner can
waste most of the attainable value, and a reward penalty must be tuned to
the instance. New instructions take effect at the next decision while the
plan is recomputed in the background, and stale plans cannot overwrite newer
ones. The method has been evaluated in simulation only; its language front
end has been tested on 50 instructions with one language model.
\end{abstract}}

2026-11-28 - External reviews (Gemini, ChatGPT) triaged

Gemini: its "critical" findings (Algorithm 2 membership, Lemma IV.2(a) negation, italic max, "V^sate", overlapping floats) were artifacts of PDF text extraction; the source and the rendered pages are correct. Fixed: forward-feasibility indexing, the convergence sentence in III-C, the Table I caption, A-LAMP named in the text.

ChatGPT, adopted (each one sentence to one paragraph):
1. Remark after Definition III.1: a fixed-rule ICMDP is an MDP with state-dependent action sets; the decomposition is kept for ownership, separate validation, updates without changes to R or P, and audit attribution.
2. Section VI-A: versioned ICMDP with rules I^(1), I^(2), ... and version index nu_t, A_t(s) = A_0(s) cap I^(nu_t)(s); value functions are per version.
3. Update protocol: the candidate is always the complete specification (additions composed by union, removals named), and the validated specification can be rendered deterministically for operator confirmation.
4. Assumption A5: each decision reads the hold flag and one active version before dispatch. Algorithm 2 now checks the hold flag first.
5. After Proposition IV.6: global feasibility does not imply nonempty robust sets.
6. Theorem V.5 renamed "Greedy runtime repair".
7. Section V-A cites Bertsekas (1975) on exact penalties; Theorem V.1 is positioned as the ICMDP counterpart.
8. Stopping rule stated for gamma in (0,1); 6 ft = 1.8288 m; docking count replaced by attempt times; timer obligation wording; run-in heading punctuation; PDF metadata; keywords alphabetical; abstract says "author-written" (200 words).

Not adopted: new benchmarks, stronger runtime baselines, a larger multi-model parser study, Z3 comparison and real concurrency experiments (future work, not this round); three-contribution restructure, research questions and a new title (churn); solver-timeout and invalid-Q handling (implementation detail; our exhaustive check is complete).

Deferred by the user (2026-11-28): the AI-use disclosure is left out for now; the authors will review and revise the paper before finalization and decide it then. No Zenodo DOI for now.

2026-11-28 - Repository cleanup

1. sim/ removed from the paper repository; the code, results and figures live in github.com/b630-s/intent-constrained-mdp, and figures/ holds copies of its figure PDFs. All earlier versions of sim/ remain in this repository's git history.
2. Removed: image1.png (unused by any version of the paper), old_v1_main.tex and old_v1_references.bib (identical to commit b5cca3e), backups/ (identical to commit b0850e4), output/review-markup (old build files). The two August manuscript PDFs from the root moved to output/pdf with the other old manuscripts.
3. README and .gitignore updated for the new layout. An Overleaf upload bundle (main.tex, references.bib, figures/) is in output/overleaf and output/icmdp_overleaf.zip.

2026-11-28 - ChatGPT second-round review triaged

Adopted:
1. Assumption A5: activation, hold transitions, and action authorization are linearizable; an authorization overtaken by an activation is re-evaluated before dispatch (reading one version before dispatch was not enough).
2. Algorithm 1: new deterministic step "resolve g against g^(v); reject unnamed removals", so preserving earlier restrictions is a protocol property, not parser behavior. E9 states that its inputs are complete specifications, so resolution is the identity there (the code is unchanged and consistent).
3. Section IV-B: empty parser output is rejected, but an explicit revocation of the last prohibition may activate the empty specification (c(empty) = A).
4. After Theorem VI.2: parts (c) and (d) assume the exact old optimum; with overlapping updates, replanning starts from the latest values (convergence by contraction; monotonicity and the stale bound need the exact optimum; compliance holds regardless). Algorithm 1 replans "from the latest values", which is what the implementation does.
5. Definition III.4: admissibility required along trajectories from s, not globally. Algorithm 1 marks the fallback branch as relevant only under relaxed feasibility.
6. Abstract: "coNP-complete verification checks"; parser result as "no incorrect rule was accepted in a preliminary study of 50 author-written instructions" (also in the Conclusion). Abstract at 200 words.
7. Remark after Definition III.1: "its optimization machinery is inherited" (the old wording implied every later result was known).
8. Targeted literature check (exact penalties in MDPs, post-shield loss, runtime shield changes, greedy-loss bounds). Added: Zhang et al. P3O (IJCAI 2022, exact penalty for expected-cost CMDPs, next to Bertsekas); Brorholt et al. (AISoLA 2023, post-shield optimality loss observed empirically; Theorem V.5 bounds it); Konighofer et al. online shielding and Pranger et al. adaptive shielding (arXiv; shields recomputed as the environment model changes, not on operator rule replacement); Singh and Yee (1994) as the source of the greedy-policy bound in Theorem VI.2. No prior statement of the critical penalty as an advantage under the constrained optimum, or of a sharp loss bound for greedy repair, was found in this check.

Not adopted: code-availability paragraph in place of the footnote (no gain); the suggested AI-use acknowledgment (deferred by the user to finalization); DOI archive (deferred).

2026-11-28 - Future Directions removed

1. Subsection IX-D deleted: each item was already stated in Threats to Validity, Limitations, Section IV-B or the Conclusion, and its three references are cited elsewhere.

2026-11-29 - Humanizing pass merged

1. Plan in humanize_plan.md: three continuous blocks, prose only. Abstract to Section II (Parag), Sections III-VI (Baljeet), Section VII to the Conclusion (Subhabrata). Drafts are kept locally in archive/humanizing-2026-11-29/ (not in git).
2. Each draft was reviewed against the baseline; changes that weakened a claim, dropped a hedge or qualifier, or changed a technical term were reverted (9 in block 1, 14 in block 3). An earlier draft of block 3 was replaced.
3. Merged result verified against tag backup-2026-11-29: inline math, citations, references, labels, section headings, numbers, footnotes, all 54 theorem, proof, equation, algorithm, table, example and figure environments, and Assumptions A1-A5 unchanged. Words +0.4%, semicolons 191 -> 105, "rather than" 12 -> 2, no em dashes. Abstract 182 words; 18 pages.
4. Drafting fix in Section IV-B: "Two further limits ... First," had no second item; now "The language has a second deliberate limit".

2026-11-29 - Astra (ultra) and Fable reviews addressed

Reviews: archive/reviews/2026-11-29_astra-ultra.md (R01-R27) and archive/reviews/2026-11-29_fable.md (F01-F29), kept locally (not in git). Rule applied: no scope increase; claims narrowed or assumptions stated instead of adding machinery.

Code repository (intent-constrained-mdp):
1. R01: audit_compliant() no longer counts a decision without a recorded admissible set as compliant (the ungated arm of scenario A had passed the check while violating on 30.9% of decisions). Results regenerated in full from the new source revision.
2. R26/F15/F25: figure lettering at 8 pt; legends moved or shortened so nothing overlaps; Fig. 6(a) axis uses V*_{I_2}.

Paper, errors corrected:
3. F01/R04: Algorithm 1 no longer has the unreachable fallback branch; text says an unsatisfiable feasibility formula already gives forward feasibility, and a deployment that accepts a potential conflict must check forward feasibility itself.
4. R01/F12/R13: audit claims restricted to gated runs; one audit record (Algorithm 2, with proposal version and reason) used by Fig. 1 and Section VII-A; Fig. 1 gate box shows the robust set.
5. F11/R05: the warm start gives upper bounds only for a tightening started from the exact old optimum; E4 checks are stated as numerical.
6. F04/R15: activation latency taken from the released results, with the timed stages and mask caching stated.
7. R06/R07/R08/F10: headline results carry their conditions (full support fails when an excluded action is reachable; the gate bound is for greedy repair of the unconstrained optimum or the old optimum after tightening; the penalty endpoint and the strict threshold for all optimal policies).
8. R16, R17/F22, R18/F28, R10, R12, R14/F20, R19, R20: window denominators, the 6.5 ft witness [1.9812, 2], reported precision, the softmax-logits claim, validator versus parser, comparators and certificate size, the parser prompt, and the reproduction footnote.

Paper, precision and presentation:
9. F03: Definition VI.1 (versioned ICMDP). F14/R02: explicit rejection of unnamed removals; resolution stated as outside the core language and not exercised by the experiments. R03: one message at a time on the instruction channel. R09: pass-or-repair versus the stale argmax; Theorem VI.3(b) runtime clause under A1/A5.
10. F05: abstract defines its symbols (194 words). F06: internal review comment removed from the preamble. F07/R27, F08/R11, F09, F19, F23, F24, F26, F29, F15 (version index nu, simplex P(A), absorbing state z), F25 (Fig. in running text), R21 (Safety Chip feedback; Table I column test).
11. References: added Sha 2001, Wabersich et al. 2023, Yu et al. 2023, Ma et al. 2024, Raman et al. 2013, Massiani et al. 2023 (F16, R22); archival versions for Konighofer et al. and Pranger et al., pages for Lou et al. (R24, F27).
12. Length: Section IV-B limits merged into one paragraph, preliminaries shortened. The paper is 19 pages.

Not done here (submission copy, decided at finalization): F02/R23 T-ASE requirements (Note to Practitioners, double-anonymous PDF and code link, page limit); F17 full affiliations. Not changed: F21 (the gamma = 0 remark in the proof of Proposition V.3 is correct and Astra verified it); F18 larger cuts (Table II, Example V.4) left to the authors.

2026-11-29 - Astra round 2 and authors' motivation

Review: archive/reviews/2026-11-29_astra-ultra-round2.md (B01-B12, minor revision), kept locally (not in git).

1. Authors' motivation added (Introduction, second paragraph): the work grew out of experiments with agentic AI for e-commerce workflows; recognizing intent was not enough, later decisions had to respect stated, changing restrictions. One sentence in the Conclusion ties back to those workflows as future work; one sentence in Section VIII-A gives the authors' practical lesson.
2. B01: Section IV-C states that Theorem IV.4 assumes exact rational arithmetic and that the released checker works in floating point.
3. B02: the protocol records which inclusions are certified; neither leaves the order unresolved.
4. B03: Definition IV.1 is scoped to complete specifications; resolution of edits is an external step with the operator's authorized removals; E9 text names the checks it ran.
5. B04: latencies are defined only when their end event occurs; Theorem VI.3(a) is stated per dispatched decision; the channel serializes messages until activation or rejection, and the hold is released only on activation.
6. B05: "only above" removed from the critical-penalty headline (abstract, Section V-A, Conclusion). Abstract 189 words.
7. B06: the 1.25 vs 4.29 comparison is described as the stale policy kept indefinitely; Theorem VI.3(d) as a bound on that policy's value.
8. B07: Algorithm 2 outputs the authorized action; the audit trace also stores the controller's executed action.
9. B08: the zero-budget CMDP comparison stated in its two precise senses; E7 says the final greedy policies had no discounted violations from rho.
10. B09: Theorem V.5(b) described as one sufficient condition; the Discussion opener states the proven fact.
11. B10: reproduction footnote names d31c629, 4784be4, 614e172 and 142cfd4, and how to repeat model calls.
12. B12: 191.9 and 44.9 ms.
Still 19 pages. B11 (anonymized T-ASE copy, Note to Practitioners) remains for the submission copy.

2026-11-29 - Astra readiness check (archive/reviews/2026-11-29_astra-readiness.md): verdict "proceed to submission preparation". Applied its two wording fixes: Theorem VI.3(d) described as bounding the loss if the stale policy is retained (Section VII-C), and the equation in Definition IV.1 scoped to complete replacement specifications, with the resolver's output compiled for edits. Remaining for upload: anonymized T-ASE copy, Note to Practitioners, cover letter and supplementary files.

2026-11-29 - Voice pass: three sentences in the authors' voice confirmed true by the authors (Section VII-C: the 160x penalty gap, the small warm-start saving, a never-violating gate nearly stopping the robot); Discussion and Conclusion rewritten with each condition stated once; review-round sentences in Sections IV-C, VI-B and VII-A merged into their paragraphs. Math, numbers, citations, labels and all formal environments unchanged; 19 pages.
Section III-A: two sentences in the authors' voice on what was tried first (defining the ICMDP as a new class of MDP) and why the contribution moved to what the separation enables.

TBD

Pending
1. Parser study: done with gpt-6.1-terra. Optional: add Claude (needs ANTHROPIC_API_KEY in the code repo's .env) and a Codex/other-model comparison; then update Table VI.
3. Humanizing pass done (2026-11-29). Remaining: authors' own revision, length optimization, and a final proofread. Venue: IEEE T-ASE is the working target; check its page limit (paper is 19 pages; Table II and Example V.4 are the main cut candidates).
6. Done: code repository public at github.com/b630-s/intent-constrained-mdp. Rotate the OpenAI key that was exposed.

7. At finalization: the authors decide the IEEE AI-use disclosure (acknowledgments) after their own review and revision; optionally archive the code release with a DOI.

Later
4. More simulator realism if reviewers ask: several workers, a learned (non-tabular) policy, or a second task. E8 already covers six variant instances.
5. Final pass on selling points once the parser study and the intro paragraph are settled.
