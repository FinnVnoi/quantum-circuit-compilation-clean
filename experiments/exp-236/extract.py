"""Record which of the 33 rotations fire on every valid x and check seed independence.

Each rotation j is retagged with 2**(TOP - j) units of 2**-64 turns. Clifford, T and sign
phases are multiples of 1/8 turn (2**61 units), so they stay in the top three bits and the
tags never carry into them. One pass of the original circuit gives the exact baseline phases.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import kickmix as km
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / 'out'
SOURCE = ROOT / 'experiments/exp-226/out/invsqrt.kmb'
SOURCE_SHA256 = '620826329e008b34f7575aba8609e3729c090c55c1bcde369a64f92026bf0d7b'
RECEIPT = ROOT / 'experiments/exp-226/upstream_inverse.json'
sys.path.insert(0, str(ROOT / 'data/verifiers/invsqrt'))
import verify_submission_invsqrt as v  # noqa: E402

SPEC = v.ProblemSpecInvSqrt.for_n_p(10)
TOP = 60
N_ROT = 33
FIXED = np.uint64(~((1 << 61) - 1) & ((1 << 64) - 1))
BATCH = 4096
getcontext().prec = 120


def load():
    """Return the pinned circuit, its KMX rows, the rotation line indices and angles."""
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError('source inverse hash mismatch')
    circuit = km.Circuit.from_file(SOURCE, format='kmb')
    rows = str(circuit).splitlines()
    depth, sites = 0, []
    for i, row in enumerate(rows):
        op = row.split(' ', 1)[0]
        if op == 'PUSH_CONDITION':
            depth += 1
        elif op == 'POP_CONDITION':
            depth -= 1
        elif op == 'Z_POW' and v.z_pow_class(Fraction(row.split()[2])) == 'rotation':
            if depth or ' if ' in row:
                raise ValueError(f'rotation at row {i} does not run in every shot')
            sites.append(i)
    if len(sites) != N_ROT:
        raise ValueError(f'expected {N_ROT} rotations, found {len(sites)}')
    angles = [Fraction(rows[i].split()[2]) for i in sites]
    return circuit, rows, sites, angles


def tagged_circuit(rows, sites):
    rows = rows.copy()
    for j, i in enumerate(sites):
        wire = rows[i].split()[1]
        rows[i] = f'Z_POW {wire} {format(Decimal(2) ** (TOP - 63 - j), "f")}'
    return km.Circuit('\n'.join(rows))


def phases(circuit, seed, xs):
    """Shot phase of every x in units of 2**-64 turns, one shot per x."""
    sim = km.Simulator(batch_size=BATCH, debug_print=False, counting_operations=False, seed=seed)
    register, _ = v.validate_registers(circuit, SPEC)
    out = np.empty(len(xs), dtype=np.uint64)
    for start in range(0, len(xs), BATCH):
        block = xs[start:start + BATCH]
        sim.clear_for_shot()
        sim.write_across_shots(register, v.to_bits(np.resize(block, BATCH), SPEC.width))
        sim.do(circuit)
        out[start:start + len(block)] = [v.half_turns_to_units(sim.read_shot_phase(i))
                                         for i in range(len(block))]
    return out


def fire_bits(tags, j):
    return (tags >> np.uint64(TOP - j)) & np.uint64(1)


def reconstruct(tags, units):
    """Exact phase for a vector of rotation angles given in 2**-64-turn units."""
    phase = tags & FIXED
    for j, u in enumerate(units):
        phase += fire_bits(tags, j) * np.uint64(u % (1 << 64))
    return phase


def margins(theta, target, tol):
    """The verifier's per-x margin tol - |error| in units, or None if any x fails."""
    used = np.abs((theta - target).view(np.int64)).view(np.uint64)
    if np.any(used > tol):
        return None
    return tol - used


def main():
    OUT.mkdir(exist_ok=True)
    circuit, rows, sites, angles = load()
    xs = np.arange(1, SPEC.max_x + 1, dtype=np.uint64)
    start = time.time()
    theta = phases(circuit, 236, xs)
    tags = phases(tagged_circuit(rows, sites), 237, xs)
    again = phases(tagged_circuit(rows, sites), 238, xs)
    units = [v.half_turns_to_units(a) for a in angles]
    diff = np.abs((reconstruct(tags, units) - theta).view(np.int64))
    target, tol = v.reference_values(SPEC, xs)
    margin = margins(theta, target, tol)
    min_margin = int(margin.min())
    eps = math.pi * min_margin / 2**64 / N_ROT
    receipt = json.loads(RECEIPT.read_text())
    report = dict(
        source_sha256=SOURCE_SHA256,
        rotation_rows=sites,
        inputs=len(xs),
        seeds=[236, 237, 238],
        seed_independent=bool(np.array_equal(tags, again)),
        low_bits_set=int(np.count_nonzero(tags & np.uint64((1 << (TOP - N_ROT + 1)) - 1))),
        max_reconstruction_units=int(diff.max()),
        min_margin_units=min_margin,
        min_margin_trillionths=min_margin * 1e12 / 2**64,
        min_margin_x=int(margin.argmin() + 1),
        eps=eps,
        receipt_eps=receipt['rotation_eps'],
        runtime_s=round(time.time() - start, 1),
    )
    print(json.dumps(report, indent=2))
    if not report['seed_independent'] or report['low_bits_set']:
        raise AssertionError('tags depend on the seed or overlap the rotation bits')
    if report['max_reconstruction_units'] > N_ROT or not math.isclose(eps, report['receipt_eps'], rel_tol=1e-9):
        raise AssertionError('tag reconstruction disagrees with the circuit or the receipt')
    np.save(OUT / 'tags.npy', tags)
    np.save(OUT / 'theta.npy', theta)
    (HERE / 'extract.json').write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
