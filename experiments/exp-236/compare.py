import kickmix as km
import numpy as np
from pathlib import Path
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb"))
cand=Path("experiments/exp-235/invsqrt.kmb").read_text() if Path("experiments/exp-235/invsqrt.kmb").exists() else ""
xs=np.arange(1,17,dtype=np.uint64)
def run(src):
 sim=km.Simulator(batch_size=len(xs),seed=123,debug_print=False,counting_operations=False)
 wires=km.array([km.q(i) for i in range(36)])
 sim.clear_for_shot(); sim.write_across_shots(wires,((xs[None,:].astype(np.uint64)>>np.arange(36,dtype=np.uint64)[:,None])&1).astype(bool));sim.do(km.Circuit(src))
 return [sim.read_shot_phase(i) for i in range(len(xs))], [sim.read_across_shots(w) for w in wires]
for name,src in [("orig",orig),("cand",cand)]:
 p,q=run(src);print(name,[float(x) for x in p])


