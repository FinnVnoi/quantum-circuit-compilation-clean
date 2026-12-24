"""Maximize the minimum phase margin over all valid x by shifting the 33 rotation angles.

Works in exact 2**-64-turn units. A shift of rotation j adds delta_j to the phase of every x
on which rotation j fires, so the new phase is linear in the shifts and the final check is
exact. Two LPs are solved by constraint generation (exp-187 method):

  direct      shifts only, which is what compile.py can write without new gates;
  intercept   shifts plus a free global phase, an upper bound used only for diagnosis.
"""
import json
import math
from pathlib import Path
import sys
import time

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract import HERE, N_ROT, OUT, SPEC, fire_bits, load, margins, reconstruct, v  # noqa: E402

TRILLION = 1e12 / 2**64  # trillionths of a turn per unit
RECEIPT = json.loads((HERE.parents[1] / 'experiments/exp-226/upstream_inverse.json').read_text())


def solve(bits, error, tol, intercept, active, bound=2000.0):
    """Constraint generation: returns shifts (trillionths), optional intercept, bounds."""
    n = N_ROT + int(intercept)

    def rows(idx):
        a = np.stack([fire_bits(bits[idx], j).astype(float) for j in range(N_ROT)], axis=1)
        if intercept:
            a = np.column_stack((a, np.ones(len(idx))))
        return a

    for step in range(200):
        a = rows(active)
        e, t = error[active], tol[active]
        lhs = np.vstack((np.column_stack((a, np.ones(len(a)))), np.column_stack((-a, np.ones(len(a))))))
        rhs = np.r_[t - e, t + e]
        sol = linprog(np.r_[np.zeros(n), -1.0], A_ub=lhs, b_ub=rhs,
                      bounds=[(-bound, bound)] * n + [(None, None)], method='highs')
        if not sol.success:
            raise RuntimeError(sol.message)
        x = sol.x[:n]
        shift = error.copy()
        for j in range(N_ROT):
            shift += fire_bits(bits, j) * x[j]
        if intercept:
            shift += x[-1]
        slack = tol - np.abs(shift)
        upper, lower = float(sol.x[-1]), float(slack.min())
        if upper - lower < 1e-7:
            return x, dict(upper=upper, lower=lower, rounds=step + 1, constraints=int(len(active)))
        worst = np.argpartition(slack, 511)[:512]
        active = np.union1d(active, worst)
    raise RuntimeError('constraint generation did not converge')


def predicted_cost(min_margin_units):
    eps = math.pi * min_margin_units / 2**64 / N_ROT
    t = RECEIPT['t_count'] + N_ROT * v.rotation_t_count(eps)
    return eps, RECEIPT['num_qubits'] * (RECEIPT['toffoli_count'] + t / v.T_PER_TOFFOLI)


def main():
    start = time.time()
    _, _, sites, angles = load()
    tags = np.load(OUT / 'tags.npy')
    xs = np.arange(1, SPEC.max_x + 1, dtype=np.uint64)
    target, tol_units = v.reference_values(SPEC, xs)
    units = [v.half_turns_to_units(a) for a in angles]
    base = reconstruct(tags, units)
    base_margin = margins(base, target, tol_units)
    error = (base - target).view(np.int64) * TRILLION
    tol = tol_units * TRILLION
    slack = tol - np.abs(error)
    seed_rows = np.union1d(np.argpartition(slack, 2047)[:2048], np.arange(0, len(xs), 2048))
    report = dict(baseline=dict(min_margin_units=int(base_margin.min()), x=int(base_margin.argmin() + 1),
                                cost=predicted_cost(int(base_margin.min()))[1],
                                receipt_cost=RECEIPT['score']))
    shifts = {}
    for name, intercept in (('direct', False), ('intercept', True)):
        x, info = solve(tags, error, tol, intercept, seed_rows)
        info['shifts_trillionths'] = [float(d) for d in x[:N_ROT]]
        if intercept:
            info['intercept_trillionths'] = float(x[-1])
        report[name] = info
        print(name, {k: info[k] for k in ('upper', 'lower', 'rounds', 'constraints')}, flush=True)
        if name == 'direct':
            shifts = x[:N_ROT]

    # Exact check of the direct solution in integer units.
    new_units = [u + int(round(d / TRILLION)) for u, d in zip(units, shifts, strict=True)]
    exact = margins(reconstruct(tags, new_units), target, tol_units)
    if exact is None:
        raise AssertionError('rounded shifts violate the tolerance')
    eps, cost = predicted_cost(int(exact.min()))
    report['exact'] = dict(min_margin_units=int(exact.min()), min_margin_trillionths=float(exact.min() * TRILLION),
                           x=int(exact.argmin() + 1), eps=eps, predicted_cost=cost,
                           predicted_saving=RECEIPT['score'] - cost,
                           margin_gain=float(exact.min() / base_margin.min() - 1))
    report['rotation_rows'] = sites
    report['new_units'] = [int(u % (1 << 64)) for u in new_units]
    report['runtime_s'] = round(time.time() - start, 1)
    print(json.dumps(report['exact'], indent=2))
    (HERE / 'fit.json').write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
