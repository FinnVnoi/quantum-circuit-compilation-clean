from pathlib import Path
import kickmix as km
root=Path("experiments/exp-237")
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
enc=frag[:13]
candidate=orig[:31277]+enc+orig[31277:]
text="\n".join(candidate)
root.joinpath("invsqrt.txt").write_text(text+"\n")
km.Circuit(text).to_file(root/"invsqrt.kmb",format="kmb")
print(len(candidate),sum(x.startswith("HMR") for x in candidate),km.Circuit(text).operation_statistics())
