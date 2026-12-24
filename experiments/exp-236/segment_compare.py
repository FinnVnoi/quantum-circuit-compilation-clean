from pathlib import Path
import kickmix as km
import numpy as np
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
def run(lines,seed=7):
 sim=km.Simulator(batch_size=1,seed=seed,debug_print=False,counting_operations=False)
 wires=km.array([km.q(i) for i in range(36)])
 sim.clear_for_shot(); sim.write_across_shots(wires,((np.array([[1]],dtype=np.uint64)>>np.arange(36,dtype=np.uint64)[:,None])&1).astype(bool))
 sim.do(km.Circuit(chr(10).join(lines)))
 return float(sim.read_shot_phase(0)), [int(bool(x[0])) for x in sim.read_across_shots(wires)]
for seed in range(8):
 a=run(orig[:31091]+orig[31091:31143],seed)
 b=run(orig[:31091]+frag,seed)
 print(seed,a[0],b[0],b[0]-a[0],a[1][:34]==b[1][:34])
