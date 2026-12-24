from pathlib import Path
import kickmix as km
root=Path("experiments/exp-240")
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
enc=frag[:13]
candidate=orig[:31091]+enc+orig[31091:]
undo=list(reversed(enc))
out=[]
for line in candidate:
 if line=="HMR q28 b999": out.extend(undo)
 out.append(line)
text=chr(10).join(out)
root.joinpath("invsqrt.txt").write_text(text+chr(10))
km.Circuit(text).to_file(root/"invsqrt.kmb",format="kmb")
print(len(out),sum(x.startswith("HMR") for x in out),km.Circuit(text).operation_statistics())
