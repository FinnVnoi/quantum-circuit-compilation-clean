from pathlib import Path
import kickmix as km
root=Path("experiments/exp-238")
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
enc=frag[:13]
# insert encoding before q28 HMR, then undo target modifications before each original measurement
prefix=orig[:31277]+enc
suffix=orig[31277:]
# q30 is modified by CX q23 q30, restore before HMR q30
candidate=prefix + ["CX q23 q30"] + suffix[:1] + suffix[1:]
text=chr(10).join(candidate)
km.Circuit(text).to_file(root/"invsqrt.kmb",format="kmb")
print(len(candidate),sum(x.startswith("HMR") for x in candidate))
