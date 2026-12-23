"""Emit the compressed fragment from after line 31091 through 31143."""
import json
from encode import HERE, FLAGS, km, hashlib


def fragment(rows, spec):
    kept, dropped = spec["kept"], spec["dropped"]
    assert spec["after"] == 31091
    mask = 0
    for row in rows[31001:31091]:
        if row.endswith(" q33"):
            mask ^= 1 << int(row.split()[1][1:])
    def toggle(value):
        return [f"CX q{i} q33" for i in range(36) if value >> i & 1]

    lines = toggle(mask)
    for wire, bits in zip(kept, spec["masks"], strict=True):
        lines.extend(f"CX q{w} q{wire}" for i, w in enumerate(dropped) if bits >> i & 1)
    for w, terms in zip(dropped, spec["repairs"], strict=True):
        lines.append(f"HMR q{w} b0")
        for a, b in terms:
            gate = f"Z q{kept[a]}" if a == b else f"CZ q{kept[a]} q{kept[b]}"
            lines.append(gate + " if b0")
    current = 0
    for row in rows[31091:31143]:
        if row.endswith(" q33"):
            mask ^= 1 << int(row.split()[1][1:])
            continue
        if row.startswith(("CCX", "CSWAP")):
            key = sum(((mask >> w) & 1) << i for i, w in enumerate(FLAGS))
            new = (mask & (1 << 24)) | sum(1 << kept[j] for j in spec["controls"][str(key)])
            lines.extend(toggle(current ^ new))
            current = new
        lines.append(row)
    assert mask == 0
    return lines + toggle(current)


if __name__ == "__main__":
    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == json.loads(
        (HERE.parent / "exp-231/inverse.json").read_text())["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    (HERE / "reference.txt").write_text("\n".join(rows[31091:31143])+"\n")
    lines = fragment(rows, json.loads((HERE / "encoding.json").read_text()))
    circuit = km.Circuit("\n".join(lines))
    assert circuit.operation_statistics().num_toffoli_like == 14
    (HERE / "fragment.txt").write_text("\n".join(lines)+"\n")
