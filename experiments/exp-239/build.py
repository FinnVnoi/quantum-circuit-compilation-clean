from pathlib import Path
import kickmix as km
root=Path("experiments/exp-239")
orig=str(km.Circuit.from_file("experiments/exp-230/out/invsqrt.kmb",format="kmb")).splitlines()
frag=Path("experiments/exp-235/fragment.txt").read_text().splitlines()
enc=frag[:13]
# Insert encoding and restore each target's old value immediately before its original HMR.
candidate=orig[:31277]+enc+orig[31277:]
# locate original HMR positions in candidate and inject inverse CX before each.
restores={
    "HMR q30 b996":["CX q23 q30"],
    "HMR q29 b997":["CX q22 q29","CX q28 q29"],
    "HMR q25 b998":["CX q23 q25","CX q22 q25"],
    "HMR q28 b999":[],
    "HMR q32 b1005":["CX q23 q33","CX q24 q33","CX q25 q33","CX q26 q33","CX q28 q33","CX q30 q33"],
    "HMR q33 b1006":[],
    "HMR q26 b1001":["CX q23 q26","CX q22 q26"],
}
out=[]
for line in candidate:
    if line in restores:
        out.extend(restores[line])
    out.append(line)
text=chr(10).join(out)
root.joinpath("invsqrt.txt").write_text(text+chr(10))
km.Circuit(text).to_file(root/"invsqrt.kmb",format="kmb")
print(len(out),sum(x.startswith("HMR") for x in out),km.Circuit(text).operation_statistics())
