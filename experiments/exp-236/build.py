from pathlib import Path
import kickmix as km
root=Path("experiments/exp-236")
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
frag=[line.replace("b0","b999",1) if 13<=i<=18 else line.replace("b0","b1002",1) if 19<=i<=22 else line.replace("b0","b1003",1) if 23<=i<=26 else line for i,line in enumerate(frag)]
candidate=orig[:31091]+frag+orig[31143:31277]+orig[31279:31317]+orig[31318:31325]+orig[31326:]
text="\n".join(candidate)
root.joinpath("invsqrt.txt").write_text(text+"\n")
km.Circuit(text).to_file(root/"invsqrt.kmb",format="kmb")
print(len(candidate),km.Circuit(text).operation_statistics())
