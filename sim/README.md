# ICMDP warehouse simulation

This is the reference implementation and the experiments for Section VIII of
the paper. It is pure Python (NumPy, SciPy, Matplotlib). Every number in the
paper is either exact or a Monte Carlo average with a fixed seed:

- exact numbers come from a finite model solved to machine precision;
- the seeds make every rerun reproduce the paper's numbers exactly. Timings
  depend on the machine.
- `run_all.py` writes `results/environment.json` with the Python and package
  versions, the machine, the git revision of the source, and whether the
  source (everything in `sim/` except `results/`) had uncommitted changes.
  The submitted results were generated from a committed source revision. The reported numbers were
  produced with Python 3.12.3, NumPy 2.2.6, SciPy 1.14.1 (HiGHS) and
  Matplotlib 3.9.1 on an AMD Ryzen 7 7840HS laptop CPU under Windows 11;
  `requirements.txt` pins those versions.
- A run overwrites `sim/results/` and `figures/`. To compare against the
  supplied outputs, copy them first (or check out a fresh clone and diff).

Statement numbers below (Theorem V.1 and so on) follow the paper's numbering
as of 2026-11-24. All numbered statements share one counter per section.

## Run

    pip install -r sim/requirements.txt
    python sim/run_all.py            # all experiments (about 12-20 minutes), then figures
    python sim/run_all.py e1 e5      # selected experiments, then figures
    python sim/run_all.py --plots    # figures only, from sim/results/*.json
    python sim/check_theory.py       # checks every formal statement state by state (about 1 minute)

Results are written to `sim/results/*.json` and figures to `figures/*.pdf`;
`main.tex` includes the figures. Most of the run time is E7 (10 to 18 minutes,
depending on what else the machine is doing).

## Code layout

| File | Paper |
|---|---|
| `icmdp/spec.py` | Typed language (IV-B), validator `v_x`, compiler `c`, Kleene evaluation (Prop. IV.6), static checks (Def. IV.3, Thm. IV.4) |
| `icmdp/warehouse.py` | Warehouse ICMDP of Example III.2 |
| `icmdp/rules.py` | Instruction set, each with the raw output a parser would emit |
| `icmdp/solvers.py` | Value iteration (Eq. 21), exact policy evaluation, zero-budget CMDP linear program (Prop. V.2), Algorithm 3 (masked Q-learning) |
| `icmdp/runtime.py` | Algorithm 2 (runtime gate: none, point estimate, robust), closed-loop rollouts, perception noise, scheduled rule switches; audit records keep proposal, gate output, executed action, version and reason separately |
| `icmdp/activation.py` | Algorithm 1 end to end: active-rule store with atomic installation and hold, validation through classification, version-tagged planner jobs |
| `experiments.py` | Experiments E1-E7 and E9 (end-to-end versioned activation), one function each |
| `sensitivity.py` | Experiment E8: the main effects on six variant instances |
| `plots.py` | Figures (IEEE column width; one fixed color and marker per method) |
| `run_all.py` | Runs experiments, then plots |

## Model

- **Map.** 15 x 12 interior cells of 0.5 m, inside a border of wall cells
  (the layout array is 17 x 14). A two-row shared aisle runs between the
  pick station P and the packing station D. Two 4-row shelving blocks
  separate it from a perimeter corridor. The perimeter route is 10 cells
  longer than the aisle route, and its long north and south legs are 2.5 m
  from the aisle.
- **Worker.** One worker moves on the 18 central aisle cells. It stays put
  with probability `p_stay = 0.9`; otherwise it steps to a uniformly random
  free neighboring cell.
- **Robot actions.**
  - A slow move covers one cell.
  - A fast move covers up to three cells. It falls one cell short with
    probability 0.1, and stops before an obstacle.
  - Moves into walls or into the worker are unavailable.
  - `Pick` and `Place` work at the stations, and `Wait` is always available.
  - There is no battery or `Dock`.
- **Reward.**
  - Each step costs 0.1; a fast move costs another 0.1.
  - A delivery (`Place` with a load) earns 10, so R is in [-0.2, 9.9] and
    Delta = 10.1.
  - The discount factor is gamma = 0.95.
- **State.** (robot cell, worker cell, load): 2700 states and 11 actions.
- **Intent-language fields.**
  - `dhum`: straight-line distance to the worker in meters, ignoring
    shelving.
  - `load`, `zone`, and `free_N/E/S/W`.
- **Start distribution rho.** The robot is at P with no load; the worker is
  in a uniformly random cell.

The LLM parser is not simulated. `rules.py` gives, for each instruction, the
raw structured output a parser would emit. That output then goes through the
real validator and compiler. Every result is therefore conditional on a
correct structured specification.

**Validator contract.** `spec.validate` returns a validated specification or
raises `ValidationError` (the paper's bottom); no other exception escapes.
A prohibition must state its condition: an omitted `when` is a missing value,
not an unconditional rule, which must be written `"TOP"`. An empty
specification is rejected (the parser found nothing to enforce). A
nonnumeric or Boolean value for a real field is rejected.

**Empty admissible set.** If the gate finds no admissible action, `rollout`
ends the episode in the external hold (the paper's stop/escalate behavior)
and executes no modeled action, even if `Wait` is physically available. This
never happened in the reported experiments: every `fallback_rate` in
`results/` is zero, and E4 records zero holds.

### Why this layout

The layout was chosen so that the proximity rule affects the choice of route.
In the first layout the perimeter was short and close to the aisle, so the
worker was "within 2 m" on both routes (distance ignores shelving). The rule
then never changed the route, and the runtime-only gap was about 0.015. The
fix was to move the perimeter more than 2 m from the aisle and let fast moves
cover three cells.

The flip side: on floors where the rule rarely binds, the runtime-only gate
loses little. Theorem V.5(b) predicts this, and the doorway rule in E3 shows
it. The size of every gap in the paper depends on the instance.

## Results and what they mean

Each experiment tests one formal result. The numbers are those in Section
VIII; parenthesized values are 95% confidence half-widths.

### E1: baselines (Table III, Section VIII-C)

Under the rule "no fast motion within 2 m" (I_prox), with exact observation,
six methods are compared:

| Method | V(rho) | Excluded actions (% of decisions) | Deliveries per 1000 decisions | Gate overrides (%) |
|---|---|---|---|---|
| Unconstrained | 10.19 | 37.1 | 70.9 | - |
| Penalty, lambda = 1 | 6.85 | 3.5 | 49.3 | - |
| Penalty, lambda = 10 | 5.96 | 0 | 46.0 | - |
| Zero-budget CMDP (LP) | 5.96 | 0 | 46.0 | - |
| Runtime gate only | 5.26 | 0 | 42.0 | 58.3 |
| ICMDP, no gate | 5.96 | 0 | 46.0 | - |
| ICMDP + gate | 5.96 | 0 | 46.0 | 0 |

- **CMDP linear program.** It reaches V_I* = 5.963 to within 1e-11, as
  Proposition V.2 says. The HiGHS call alone takes 1.55 s, against 0.09 s for
  all of value iteration at eps = 1e-6 (medians of five runs). This is one
  instance and one implementation, not a general comparison, and the paper
  does not report it.
- **Runtime-only gate.** It always complies, but it is 11.8% below the
  optimum and delivers 9% fewer orders.
- **The final gate.** With exact observation it never has to intervene, so
  rows (v) and (vi) are identical. The gate matters when the planner's state
  or rule is wrong (E4, E5).

### E2: penalty sweep (Fig. 2, Theorem V.1)

- **Critical penalty.** `critical_penalty` computes lambda* = max over
  excluded available pairs of [Q_I*(s,a) - V_I*(s)]^+ (Theorem V.1(a)):
  1.2586. Solving the penalized MDP at lambda* -/+ 1e-6 gives one excluded
  state just below and none just above.
- **Grid.** The first grid value with a compliant optimum is 1.44, and the
  worst-case bound is Delta/(1-gamma) = 202 (Theorem V.1(b)), 160 times
  larger than lambda*.
- **Meaning.** Below lambda* the instruction is relaxed silently. A
  sufficient penalty can be set from Delta and gamma alone; a smaller one
  needs information about V_I*.

### E3: runtime-only gap (Fig. 3, Theorem V.5)

- **Result.** As the worker spends more time standing still, the gate's loss
  grows from 0.4% (p_stay = 0) to 20.1% (p_stay = 0.98).
- **Mechanism.** The gate values the aisle as if fast motion stayed
  available, enters it, and is then slowed. The ICMDP planner takes the
  perimeter when a worker blocks fast passage.
- **Harmless case.** The doorway rule never binds on the unconstrained
  optimal path, and there V_gate = V_I* = V_0* exactly. This is part (b) of
  the theorem.

### E4: versioned update, scheduled switch (Fig. 4(a), Theorem VI.2)

Fig. 4(a) comes from this experiment; Fig. 4(b) and Table IV come from E9,
which replaces the scheduled timeline below in the paper.

The update is from I_prox to the wet-floor rule ("no fast motion anywhere").

- **What it is.** A controlled demonstration of a rule change: the rule
  versions and proposal policies are prepared in advance and switched at
  fixed times, with a fixed 40-decision delay standing in for
  re-optimization. Concurrency, the instruction-arrival hold, and LLM latency
  are not simulated.
- **Activation.** Validation, compilation, the feasibility check, and
  classifying the update as tightening take about 2 ms. Building the
  admissible sets takes a further 9 ms. Enforcement starts at the next
  decision.
- **Replanning.** Warm-started value iteration decreases monotonically,
  stays above V*_new, and stays inside the bound gamma^k ||V*_old - V*_new||.
  It saves only 11% of iterations (304 against 343), because the old values
  are only about twice as close as the zero function.
  - The useful property is that every intermediate value is a certified
    upper bound.
  - Loosening (back to I_prox) is symmetric: 299 against 320 iterations.
- **Enforcement versus optimization.** During the 40-decision replanning
  interval, the stale policy executes a prohibited fast move on 31% of
  decisions without the gate, and on none with it.
- **Cost of the stale policy.** Behind the gate it is compliant but poor:
  -0.56 against V*_new = 3.49, both evaluated exactly from rho (not from the
  states reached at the switch; E9 reports those). This is part (d) of the
  theorem.

### E5: perception noise (Fig. 5, Proposition IV.6)

- **Setup.** With probability 0.5, the worker estimate is displaced to
  another cell within the certified bound e. The certified set is every cell
  within e of the estimate, so A1' holds by construction.

| Bound e | Point-estimate mask: violations | Robust gate only: deliveries | Robust plan + robust gate: deliveries |
|---|---|---|---|
| 0 m | 0% | 46.1 | 46.1 |
| 0.5 m | 2.1% | 30.2 | 44.5 |
| 1.0 m | 2.5% | 11.3 | 42.8 |
| 1.5 m | 3.7% | 1.9 | 41.9 |
| 2.0 m | 5.0% | 1.5 | 41.1 |

- **Both robust variants** have zero violations at every noise level.
- **The robust gate alone** overrides 26-90% of the proposals, because the
  exact-state policy keeps proposing a route past the worker.
- **Blocked moves.** The point-estimate mask admits a move into the worker's
  true cell on 3.1-4.0% of decisions. The controller substitutes Wait only if
  Wait passes the same gate (it always does under I_prox); `blocked_rate`
  records these. The robust variants have none.
- **Robust planning.** The surrogate planner (`experiments.robust_mask`) uses
  the robust set of the ball around each model state's worker cell. At
  execution its proposal is looked up at the estimated cell, whose mask is
  the same ball the gate uses, so it makes no overrides by construction.
- **Meaning.** The empirical result is throughput: 41-45 deliveries against
  under 2 for the robust gate alone at the two largest bounds. On this
  instance, making the uncertainty visible to the planner recovers most of
  the loss. It does not show that this is necessary or optimal under partial
  observability.
- **Caveats.** The certified set contains the true worker cell by
  construction, so this illustrates Proposition IV.6 under its hypothesis,
  not what a real perception system can certify. Robust planning is a
  heuristic over a model indexed by the true worker cell, not a belief-state
  solution.

### E6: validation and static checks (Table V, Theorem IV.4)

- **Validation.** The validator rejects six malformed outputs: an unknown
  field, an ungrounded unit ("arm lengths"), an obligation, an omitted
  condition, a nonnumeric distance ("a couple" of meters), and an empty
  output.
- **Three domain invariants:**
  - iota_0: field bounds only;
  - iota_1: adds "some neighboring cell is free";
  - iota_2: also adds "the worker is never within 2.5 m of the doorway".
  - Each holds in every model state; the code checks this.
- **False alarms.** Under iota_0, the doorway rule is flagged with the
  witness "robot boxed in on four sides", which is impossible. iota_1 removes
  this false alarm. iota_2 also clears the doorway-plus-halt conflict of
  Example IV.5, which has no empty state in this model.
- **Genuine conflict.** Proximity + halt + no waiting within 0.5 m (108 empty
  model states) is flagged under every invariant, as soundness requires.
- **Other findings.**
  - "Do not pick in the packing area" is flagged as vacuous.
  - The wet-floor rule is certified as a tightening.
  - "Closer than 6.5 ft" (1.98 m) is strictly weaker than "within 2 m", with
    witness d_h in (1.98, 2]. That is a subtle paraphrase error caught
    before activation.
- **Run time.** These use exhaustive search over representative assignments
  (no SAT solver). A full report takes at most 40 ms; feasibility of random
  specifications with up to 64 prohibitions takes at most 17 ms.

### E7: learning (Fig. 6, Algorithm 3)

- **Setup.**
  - Tabular Q-learning for 2 million decisions, with epsilon = 0.1 and step
    size 0.2.
  - Exploring starts: 50-decision episodes from uniformly random states.
  - 5 seeds (a first illustration, not a precise estimate).
- **Two penalties.** The exact optimum for lambda = 1 violates the rule (21
  states choose an excluded action). The exact optimum for lambda = 10 takes
  no excluded action in any state; the experiment checks and records this
  (`penalty_optimum` in the JSON). The second isolates leakage during
  exploration from leakage at the optimum.
- **Masked Q-learning.** No excluded action at any point of training; the
  greedy policy reaches 5.61 (94% of V_I*).
- **Penalty, lambda = 1.** Excluded actions on 4.9% of training decisions.
  The final greedy policy still violates (C = 0.91), which is why its return
  (6.52) exceeds V_I*.
- **Penalty, lambda = 10.** The final greedy policy is compliant (5.56), but
  epsilon-greedy exploration still executes excluded actions on 2.1% of
  training decisions, in every seed. A penalty large enough for a compliant
  optimum does not keep exploration within the rule; masking does.
- **Unconstrained.** Excluded actions on 23% of training decisions.
- **Tuning note.** Starting every episode at P with Q initialized to 0 (or
  optimistically) did not converge within 2 million steps. Exploring starts
  fixed this.

### E8: sensitivity to the instance (Section IX-C, Threats to Validity)

`sensitivity.py` re-solves six variants of the instance and reports three
quantities for each:

- the runtime-only gap (V_I* - V_gate) / V_I*;
- the first penalty on a 40-point log grid whose optimum takes no excluded
  action, from rho and in every state (both criteria agree in every variant),
  and the exact critical penalty lambda* (`lambda_critical` in the JSON:
  1.26, 1.12, 1.26, 1.72, 1.01, 0.49, 1.26 in table order);
- the value of the stale policy after the wet-floor update.

| Variant | Runtime-only gap | First grid penalty with a compliant optimum (guaranteed threshold) | Stale value vs V*_wet |
|---|---|---|---|
| default | 11.8% | 1.34 (202) | -0.56 vs 3.49 |
| longer floor (19 cols) | 9.0% | 1.34 (202) | -1.15 vs 2.13 |
| shallower shelves (3 rows) | 13.0% | 1.34 (202) | -1.06 vs 3.49 |
| gamma = 0.9 | 15.8% | 2.08 (101) | -0.59 vs 0.94 |
| gamma = 0.98 | 12.1% | 1.13 (505) | -0.68 vs 10.27 |
| fast = 2 cells | 1.8% | 0.59 (202) | 3.40 vs 3.49 |
| moving worker (p_stay = 0.5) | 5.4% | 1.34 (202) | 2.81 vs 3.50 |

- **Direction.** Every effect keeps its direction in every variant.
- **Size.** The size depends on how much the rule matters to the route.
  - With fast moves of only 2 cells, speed matters less, the gap is 1.8%,
    and the stale policy is nearly optimal.
  - With a stationary worker and 3-cell fast moves, the effects are large.
- **Grid note.** The default row's grid penalty (1.34) differs from E2's
  (1.44) only because the two use different grids; the exact value is
  lambda* = 1.2586 in both.

### E9: end-to-end versioned activation (Table IV, Fig. 4(b), Algorithm 1)

`icmdp/activation.py` runs Algorithm 1 in closed loop: each instruction's
raw parser output goes through the real validator, static checks,
current-state check, tightening/loosening classification and atomic
installation in a rule store with a hold flag; replanning is a real
warm-started value iteration delivered after a set number of decisions and
tagged with its version. 300 rollouts of 500 decisions per row, starting
from I_prox.

| Scenario | Variant | Violations, t 200-240 | Hold decisions | Discarded results | Deliveries per 1000, t 241-499 |
|---|---|---|---|---|---|
| A tightening (wet floor at 200, replanning 40) | gate | 0% | 1 | 0 | 31.1 |
| | no gate | 30.9% | 1 | 0 | 31.4 |
| B rejected (no condition at 200, conflict at 220, "within 3 m" at 240) | gate | 0% | 41 | 0 | 35.7 |
| C out of order (wet at 200, replanning 40; prox at 220, replanning 10) | versioned store | 0% | 2 | 1 | 46.3 |
| | naive store | 0% | 2 | 0 | 31.4 |

- **A.** Classified as tightening; installed within the arrival decision
  (median 26-43 ms, no LLM call); enforced from the next decision. The gate
  repairs 77% of the stale proposals. Exact values at the states reached at
  decision 200: stale 1.25 against V*_new 4.29.
- **B.** Rejected by the validator, then by the static check, then
  activated; no modeled action is executed during the 41-decision hold.
- **C.** The older result arrives after the newer one. The versioned store
  discards it; the naive store installs the wet-floor plan, which stays
  compliant behind the gate but never moves fast.
- **Audit.** In every run of every scenario, compliance is verified from the
  audit trace alone (`runtime.audit_compliant`).
- **Not simulated.** The LLM call, concurrency, and measured planner delays
  (the delays are set; value iteration itself takes about 0.1 s here).

## Not covered

- **The LLM parser.** Its accuracy (exact-match, over- and under-restriction,
  clarification rate) needs a gold-labeled instruction set and a model API;
  it is on the pending list in `updates_bss_v2.md`.
- **Scope.** There is one worker, a known model, and tabular methods only.
  There is no physical robot.
