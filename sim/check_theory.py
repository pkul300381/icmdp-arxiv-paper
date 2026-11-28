"""Numerical check of the formal statements on the warehouse instance,
state by state (not only from rho). Run from the repository root:
    python sim/check_theory.py
Each line starts with OK or FAIL."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sys, json, numpy as np
sys.path.insert(0, ".")
import experiments as E, sensitivity as SE
from icmdp import solvers as S, spec, rules
from icmdp.warehouse import Warehouse
ok = lambda c: "OK " if c else "FAIL"
env, rule, M, C = E.setup()
g, D = env.gamma, env.Rmax - env.Rmin
r0, rI = S.solve_exact(env, env.A0), S.solve_exact(env, M)
print("Delta", D, "gamma", g, "worst gate bound", g*D/(1-g))
# Thm V.1
crit = E.critical_penalty(env, M, C); lam = crit["lambda_critical"]
for l, name in ((lam*0.5,"below"), (lam+1e-4,"above"), (10,"lambda=10")):
    rl = S.solve_exact(env, env.A0, R=env.R - l*C)
    exc = int((C[np.arange(env.S), rl.policy] > 0).sum())
    print(f"V.1(a) {name:9s} lam={l:.4f} excl_states={exc} max|V_lam-V_I|={np.max(np.abs(rl.V-rI.V)):.2e} V_lam>=V_I everywhere:{(rl.V>=rI.V-1e-9).all()}")
print(ok(lam <= D/(1-g)), "V.1(b) lambda*", lam, "<= Delta/(1-g)", D/(1-g))
# Prop V.2 / V.4
pi_lp, v_lp, _, _ = S.cmdp_lp(env, C, 0.0)
print(ok(abs(v_lp - rI.V @ env.rho) < 1e-8), "V.2 LP value", v_lp, "V_I*(rho)", rI.V @ env.rho)
unif = env.A0 / env.A0.sum(1, keepdims=True)
print(ok(S.evaluate(env, unif, C) @ env.rho > 0), "V.4 uniform full-support policy disc. cost", S.evaluate(env, unif, C) @ env.rho)
# Thm V.5
pg = S.gate_policy(r0.Q, M); Vg = S.evaluate(env, S.one_hot(env, pg))
print(ok((Vg <= rI.V + 1e-9).all()), "V.5(a) V_gate <= V_I* in every state")
loss = rI.V - Vg
print(ok(loss.max() <= g*D/(1-g)), "V.5(c) max state loss", loss.max(), "<= bound")
# tighter check of the proof's intermediate step: V_I*(s) <= Q0*(s, a_gate)
print(ok((rI.V <= r0.Q[np.arange(env.S), pg] + 1e-9).all()), "V.5(c) proof step V_I* <= Q0*(s,a_gate) in every state")
# E3 sweep and E8 variants
for p in (0.0, 0.5, 0.98):
    e2, _, M2, _ = E.setup(p_stay=p)
    a, b = S.solve_exact(e2, e2.A0), S.solve_exact(e2, M2)
    vg = S.evaluate(e2, S.one_hot(e2, S.gate_policy(a.Q, M2)))
    print(ok((b.V - vg).max() <= g*D/(1-g) and (vg <= b.V+1e-9).all()), f"V.5 p_stay={p} max loss {(b.V-vg).max():.3f}")
# Lemma IV.2(c) / Thm IV.4 order: wet <= prox  => masks nested, values ordered
ctx = E.invariant_levels(env)["bounds+free+doorway"]
def mk(k): return env.mask(spec.compile_spec(spec.validate(rules.INSTRUCTIONS[k][1], ctx), ctx))
Mw, Mp, Mft = mk("wet"), mk("prox"), mk("prox_ft")
print(ok((Mw <= Mp).all()), "IV.4(a) wet <= prox certified -> A_wet subset A_prox in every state")
print(ok((Mp <= Mft).all() and (Mp != Mft).any()), "IV.4 prox strictly tighter than 'closer than 6.5 ft' on the model")
Vw = S.solve_exact(env, Mw)
print(ok((Vw.V <= rI.V + 1e-9).all()), "IV.2(c) V*_wet <= V*_prox in every state")
# Thm VI.2(b) loosening: wet-optimal policy admissible under prox
print(ok(Mp[np.arange(env.S), Vw.policy].all()), "VI.2(b) wet policy never overridden under prox")
# Thm VI.2(c) greedy bound after k warm iterations
gap0 = np.max(np.abs(rI.V - Vw.V))
for k in (5, 20, 60):
    r = S.value_iteration(env, Mw, V0=rI.V, eps=0, max_iter=k)
    # value_iteration returns greedy policy for V_k
    Vk_pol = S.evaluate(env, S.one_hot(env, r.policy))
    bound = 2*g**(k+1)*gap0/(1-g)
    print(ok((Vk_pol >= Vw.V - bound - 1e-9).all() and (r.V >= Vw.V - 1e-9).all()), f"VI.2(c) k={k}: greedy loss {np.max(Vw.V-Vk_pol):.3e} <= {bound:.3e}; V_k >= V*_new")
# Thm VI.2(d) stale repair after tightening
st = S.evaluate(env, S.one_hot(env, S.gate_policy(rI.Q, Mw)))
print(ok((Vw.V - st).max() <= g*D/(1-g)), "VI.2(d) stale max state loss", (Vw.V-st).max())
print(ok((Vw.V <= rI.Q[np.arange(env.S), S.gate_policy(rI.Q, Mw)] + 1e-9).all()), "VI.2(d) proof step V*_new <= Q*_old(s,a_stale)")
# Thm IV.4 static vs model (E6)
e6 = json.load(open('results/e6_static.json'))
for k, v in e6["combos"].items():
    print(ok(v["empty_model_states"] == 0 or not v["bounds+free+doorway"]["feasible"]), "IV.4(a) soundness", k, "empty states", v["empty_model_states"], "flagged(iota2)", not v["bounds+free+doorway"]["feasible"])
