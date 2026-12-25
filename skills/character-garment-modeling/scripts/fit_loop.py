"""Generic bounded fitting block; supply real mesh/observation callbacks.
Requires NumPy and SciPy. Run python fit_loop.py --self-test for a synthetic check.
This does not implement a human template, renderer, detector, or ground truth.
"""
from dataclasses import dataclass
from typing import Callable, Mapping, Sequence
import argparse
import numpy as np
from scipy.optimize import least_squares

Array = np.ndarray

@dataclass(frozen=True)
class Rule:
    """Lower is better. Weight is for the frozen evaluation score, not fitting."""
    target: float
    tolerance: float = 0.0
    weight: float = 1.0
    required: bool = True

@dataclass(frozen=True)
class Evaluation:
    errors: Mapping[str, float]
    hard_gates: Mapping[str, bool]

@dataclass
class StepResult:
    parameters: Array
    candidate: Array
    before: Evaluation
    after: Evaluation
    accepted: bool
    all_targets_pass: bool
    residual_calls: int
    reason: str

class BudgetExhausted(Exception):
    pass

def _vector(v):
    a = np.asarray(v, dtype=float)
    if a.ndim != 1 or not a.size or not np.all(np.isfinite(a)):
        raise ValueError("Expected a nonempty finite 1-D vector")
    return a

def _inputs(x, lower, upper, scale):
    x, lo, hi, scale = map(_vector, (x, lower, upper, scale))
    if not (x.shape == lo.shape == hi.shape == scale.shape):
        raise ValueError("Parameter, bound and scale shapes must match")
    if np.any(lo >= hi) or np.any(x < lo) or np.any(x > hi) or np.any(scale <= 0):
        raise ValueError("Invalid finite bounds, start or parameter scales")
    return x, lo, hi, scale

def _indices(active, n):
    idx = np.asarray(active, dtype=int)
    if (idx.ndim != 1 or not idx.size or len(set(idx.tolist())) != idx.size
            or np.any(idx < 0) or np.any(idx >= n)):
        raise ValueError("Active parameter indices must be distinct and in range")
    return idx

def sensitivity(data_residual: Callable[[Array], Array], x, lower, upper, scale,
                active: Sequence[int], step=1e-3, relative_tol=1e-3,
                absolute_tol=0.0):
    """SVD of data-only residual Jacobian in dimensionless parameter units.
    Pass actual fixed-support observations only, excluding priors/regularizers.
    Near-zero directions are diagnostics, not proof of global identifiability.
    """
    x, lo, hi, scale = _inputs(x, lower, upper, scale)
    idx = _indices(active, x.size)
    if step <= 0 or relative_tol < 0 or absolute_tol < 0:
        raise ValueError("Invalid sensitivity settings")
    base = _vector(data_residual(x.copy()))
    jac = np.empty((base.size, idx.size))
    for column, k in enumerate(idx):
        a, b = x.copy(), x.copy()
        a[k] = max(lo[k], x[k] - step * scale[k])
        b[k] = min(hi[k], x[k] + step * scale[k])
        if b[k] == a[k]:
            raise ValueError("Perturbation too small to represent")
        ra, rb = _vector(data_residual(a)), _vector(data_residual(b))
        if ra.shape != base.shape or rb.shape != base.shape:
            raise ValueError("Fixed residual support/length required")
        jac[:, column] = (rb - ra) / ((b[k] - a[k]) / scale[k])
    _, sv, vh = np.linalg.svd(jac, full_matrices=jac.shape[0] < jac.shape[1])
    threshold = max(absolute_tol, relative_tol * sv[0])
    rank = int(np.count_nonzero(sv > threshold))
    return dict(active=idx, jacobian=jac, singular_values=sv, rank=rank,
                column_norms=np.linalg.norm(jac, axis=0),
                weak_directions=vh[rank:, :], threshold=threshold)

def _check_eval(ev, rules):
    if set(ev.errors) != set(rules) or not ev.hard_gates:
        raise ValueError("Evaluation must have all frozen metric keys and hard gates")
    for key, rule in rules.items():
        if not (np.isfinite(rule.target) and rule.target > 0
                and np.isfinite(rule.tolerance) and rule.tolerance >= 0
                and np.isfinite(rule.weight) and rule.weight >= 0
                and np.isfinite(ev.errors[key]) and ev.errors[key] >= 0):
            raise ValueError(f"Invalid error or rule: {key}")

def score(ev, rules):
    return sum(rule.weight * ev.errors[key] / rule.target for key, rule in rules.items())

def targets_pass(ev, rules):
    return (all(ev.hard_gates.values())
            and all(ev.errors[k] <= r.target for k, r in rules.items() if r.required))

def fit_block(fit_residual: Callable[[Array], Array],
              evaluate: Callable[[Array], Evaluation],
              x, lower, upper, scale, active: Sequence[int],
              rules: Mapping[str, Rule], *, max_calls=160, max_delta=1.0,
              min_improvement=1e-6, loss="linear",
              protected: Mapping[str, float] | None = None):
    """One bounded step. Fit and independently evaluate a candidate; rollback on rejection.
    Actual residual calls, including finite-difference trials, are strictly capped.
    Set protected to frozen best/locked region error caps (absolute error units).
    Baseline must satisfy non-negotiable structure gates; repair invalid mesh first.
    """
    x, lo, hi, scale = _inputs(x, lower, upper, scale)
    idx = _indices(active, x.size)
    if max_calls < 2 or max_delta <= 0 or min_improvement < 0:
        raise ValueError("Invalid budget, step or improvement")
    if not rules or not any(r.weight > 0 for r in rules.values()):
        raise ValueError("Frozen evaluation needs at least one positive weight")
    protected = dict(protected or {})
    if not set(protected) <= set(rules) or any(not np.isfinite(v) or v < 0 for v in protected.values()):
        raise ValueError("Invalid locked error caps")
    before = evaluate(x.copy())
    _check_eval(before, rules)
    if not all(before.hard_gates.values()):
        raise ValueError("Repair baseline hard-gate failures before fitting")
    if any(before.errors[k] > v for k, v in protected.items()):
        raise ValueError("Baseline violates protected caps")
    qlo = np.maximum((lo[idx] - x[idx]) / scale[idx], -max_delta)
    qhi = np.minimum((hi[idx] - x[idx]) / scale[idx], max_delta)
    calls = 0
    size = None
    best_cost = float("inf")
    best = x.copy()
    # Explicit cost encoding: callbacks supply weighted residuals. On a budget
    # exception keep the best visited trial by the actual selected robust cost.
    def cost(r):
        z = r*r
        if loss == "linear": return float(np.sum(z))
        if loss == "soft_l1": return float(np.sum(2*(np.sqrt(1+z)-1)))
        if loss == "huber": return float(np.sum(np.where(z<=1,z,2*np.sqrt(z)-1)))
        raise ValueError("Use linear, soft_l1 or huber")
    def params(q):
        v = x.copy()
        v[idx] = x[idx] + q * scale[idx]
        return v
    def residual(q):
        nonlocal calls, size, best_cost, best
        if calls >= max_calls:
            raise BudgetExhausted()
        calls += 1
        v = params(q)
        r = _vector(fit_residual(v.copy()))
        if size is None: size = r.size
        if r.size != size:
            raise ValueError("Fixed residual support/length required")
        c = cost(r)
        if c < best_cost:
            best_cost, best = c, v.copy()
        return r
    try:
        res = least_squares(residual, np.zeros(idx.size), bounds=(qlo, qhi),
                            method="trf", loss=loss, max_nfev=max_calls)
        candidate = params(res.x)
        stop = str(res.message).strip()
    except BudgetExhausted:
        candidate = best.copy()
        stop = "residual budget exhausted"
    after = evaluate(candidate.copy())
    _check_eval(after, rules)
    if set(after.hard_gates) != set(before.hard_gates):
        raise ValueError("Hard-gate keys changed")
    reasons = [f"hard_gate:{k}" for k, v in after.hard_gates.items() if not v]
    for k, rule in rules.items():
        if not rule.required:
            continue
        # Preserve passed regions; no excessive regression even in a failing region.
        cap = before.errors[k] + rule.tolerance
        if before.errors[k] <= rule.target: cap = min(cap, rule.target)
        if after.errors[k] > cap: reasons.append(f"region_regression:{k}")
    for k, cap in protected.items():
        if after.errors[k] > cap: reasons.append(f"locked_cap:{k}")
    if score(before, rules) - score(after, rules) <= min_improvement:
        reasons.append("no_fixed_score_improvement")
    accepted = not reasons
    return StepResult(candidate.copy() if accepted else x.copy(), candidate.copy(),
                      before, after, accepted, targets_pass(after if accepted else before, rules),
                      calls, "; ".join(reasons) + ("; " if reasons else "") + stop)

def _self_test():
    # Two geometric parameters, horizontal coordinate and depth. Frontal
    # projection alone cannot see depth; side projection supplies that signal.
    x = np.array([0.0, 0.0])
    lo, hi, scale = [-3,-3], [3,3], [1,1]
    front = lambda p: np.array([p[0]-1])
    both = lambda p: np.array([p[0]-1, p[1]-2])
    assert sensitivity(front,x,lo,hi,scale,[0,1])["rank"] == 1
    assert sensitivity(both,x,lo,hi,scale,[0,1])["rank"] == 2
    rules = {"front":Rule(.01), "side":Rule(.01)}
    ev = lambda p: Evaluation({"front":abs(p[0]-1), "side":abs(p[1]-2)}, {"valid":True})
    step = fit_block(both,ev,x,lo,hi,scale,[0,1],rules,max_delta=3,max_calls=100)
    assert step.accepted and step.all_targets_pass and np.allclose(step.parameters,[1,2],atol=.01)
    # Fitting to an erroneous target improves the side but regresses a passed front.
    x2 = np.array([1.0, 0.0])
    bad = lambda p: np.array([p[0]-1.3, p[1]-2])
    rejected = fit_block(bad,ev,x2,lo,hi,scale,[0,1],rules,max_delta=3,max_calls=100)
    assert not rejected.accepted and np.array_equal(rejected.parameters,x2)
    assert "region_regression:front" in rejected.reason
    limited = fit_block(both,ev,x,lo,hi,scale,[0,1],rules,max_calls=2)
    assert limited.residual_calls <= 2
    print("PASS: rank/observability, bounded fit, region rollback, actual call budget")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test: _self_test()
    else: parser.print_help()
