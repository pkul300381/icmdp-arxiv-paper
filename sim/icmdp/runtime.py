"""Runtime admissibility gate (Algorithm 2) and closed-loop rollouts with
perception noise and versioned rule updates."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .warehouse import ACTIONS


@dataclass
class Version:
    """An activated rule version: compiled rule plus its S x A mask."""
    start: int
    rule: object
    mask: np.ndarray


@dataclass
class Proposal:
    """A proposal policy that becomes available at time `start`."""
    start: int
    policy: np.ndarray     # deterministic action index per state
    Q: np.ndarray          # action values used to repair rejected proposals


@dataclass
class Noise:
    """Perception of the worker position. With probability p_err the point
    estimate is displaced to another worker cell within `radius` (Manhattan)
    of the true cell; the certified set is the ball of that radius around the
    estimate, so Assumption A1' holds by construction."""
    radius: int = 0
    p_err: float = 0.0


@dataclass
class Trace:
    reward: np.ndarray
    violation: np.ndarray
    fast: np.ndarray
    fallback: np.ndarray
    overridden: np.ndarray
    blocked: np.ndarray
    deliveries: np.ndarray
    audit: list = field(default_factory=list)

    def discounted_return(self, gamma):
        return float(np.sum(self.reward * gamma ** np.arange(len(self.reward))))


class Gate:
    """Algorithm 2. mode: 'none' (proposal executed as is), 'point' (gate on
    the point estimate, i.e. assumes A1), or 'robust' (Kleene evaluation on
    the certified set, Proposition IV.6)."""

    def __init__(self, env, mode="robust"):
        self.env, self.mode = env, mode
        self._cache = {}
        self.wait = ACTIONS.index("Wait")

    def admissible(self, version, rc, wset, ld, s_hat):
        if self.mode == "point":
            return np.nonzero(version.mask[s_hat])[0]
        key = (id(version), rc, wset, ld)
        if key not in self._cache:
            names = version.rule.robust_admissible(self.env.valsets(rc, wset, ld))
            self._cache[key] = np.array(sorted(ACTIONS.index(a) for a in names), dtype=int)
        return self._cache[key]

    def __call__(self, version, proposal, rc, wset, ld, s_hat):
        """Returns (action index, fallback flag, overridden flag). An empty
        admissible set returns action None: the gate executes no modeled
        action and hands control to the external hold (Section III), even if
        some action such as Wait would be physically available."""
        mu = int(proposal.policy[s_hat])
        if self.mode == "none":
            return mu, False, False
        adm = self.admissible(version, rc, wset, ld, s_hat)
        if len(adm) == 0:
            return None, True, True
        if mu in adm:
            return mu, False, False
        q = proposal.Q[s_hat, adm]
        return int(adm[int(np.argmax(q))]), False, True


def _ball(env, center, radius, exclude):
    out = [w for w in env.wcells
           if abs(w[0] - center[0]) + abs(w[1] - center[1]) <= radius and w != exclude]
    return out


def perceive(env, rc, wc, noise: Noise, rng):
    """Returns (point estimate of worker cell, certified set as frozenset)."""
    w_hat = wc
    if noise.radius > 0 and rng.random() < noise.p_err:
        cands = [w for w in _ball(env, wc, noise.radius, rc) if w != wc]
        if cands:
            w_hat = cands[rng.integers(len(cands))]
    wset = frozenset(_ball(env, w_hat, noise.radius, rc)) if noise.radius > 0 \
        else frozenset([w_hat])
    assert wc in wset
    return w_hat, wset


def rollout(env, versions, proposals, gate: Gate, T, rng, noise=Noise(),
            s0=None, audit=False) -> Trace:
    """Closed-loop execution for T decisions. `versions` and `proposals` are
    lists sorted by start time; at time t the latest started one is active.
    Violations are counted against the rule version active at t. If the gate
    finds no admissible action, the episode ends in the external hold: no
    modeled action is executed and later entries of the trace stay zero."""
    s = env.sample_start(rng) if s0 is None else s0
    out = {k: np.zeros(T) for k in ("reward", "violation", "fast", "fallback",
                                    "overridden", "blocked", "deliveries")}
    log = []
    vi = pi = 0
    place = ACTIONS.index("Place")
    for t in range(T):
        while vi + 1 < len(versions) and versions[vi + 1].start <= t:
            vi += 1
        while pi + 1 < len(proposals) and proposals[pi + 1].start <= t:
            pi += 1
        ver, prop = versions[vi], proposals[pi]
        rc, wc, ld = env.states[s]
        w_hat, wset = perceive(env, rc, wc, noise, rng)
        s_hat = env.index[(rc, w_hat, ld)]
        a, fb, ov = gate(ver, prop, rc, wset, ld, s_hat)
        if a is None:                        # external hold: stop the episode
            out["fallback"][t] = 1.0
            out["overridden"][t] = 1.0
            if audit:
                log.append((t, sorted(wset), vi, ACTIONS[int(prop.policy[s_hat])], "HOLD"))
            break
        executed = a
        if not env.A0[s, a]:                 # move into the true worker cell
            out["blocked"][t] = 1
            executed = gate.wait
        out["violation"][t] = float(not ver.mask[s, executed])
        out["fast"][t] = float(env.fast_mask[executed])
        out["fallback"][t] = float(fb)
        out["overridden"][t] = float(ov)
        out["reward"][t] = env.R[s, executed]
        out["deliveries"][t] = float(executed == place)
        if audit:
            log.append((t, sorted(wset), vi, ACTIONS[int(prop.policy[s_hat])],
                        ACTIONS[a]))
        s = env.sample_next(s, executed, rng)
    return Trace(**out, audit=log)
