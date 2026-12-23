"""Extend the full-body index from the pinned Human Reference Atlas GLB."""
from collections import Counter
import json
from pathlib import Path
import re
import struct
import sys
from uuid import NAMESPACE_URL, uuid5

root = Path(__file__).resolve().parents[1]
index = root / "assets/full-body/parts.json"

with Path(sys.argv[1]).open("rb") as glb:
    magic, version, _, size, chunk = struct.unpack("<4sIII4s", glb.read(20))
    if (magic, version, chunk) != (b"glTF", 2, b"JSON"):
        raise ValueError("Expected a GLB 2 file")
    model = json.loads(glb.read(size))

existing = json.loads(index.read_text())
known = {part["node"] for part in existing}
meshes = [node for node in model["nodes"] if "mesh" in node]
labels = Counter(node.get("extras", {}).get("label", "").strip().lower() for node in meshes)
root_url = "https://swormald.github.io/aspectarus-3d-human-body/full-body/"

for mesh in meshes:
    name = mesh["name"]
    if name in known:
        continue
    metadata = mesh.get("extras", {})
    label = metadata.get("label", "").strip()
    detail = re.sub(r"^(VH_M_|Allen_)", "", name).replace("_", " ")
    if not label or label == "-" or labels[label.lower()] > 1:
        label = detail
    part = {"id": str(uuid5(NAMESPACE_URL, root_url + name)), "label": label.capitalize(), "node": name}
    ontology = metadata.get("ontologyid", "")
    if re.fullmatch(r"(?:UBERON|FMA):[0-9]+", ontology):
        part["anatomyId"] = ontology
    if name == "VH_M_skin":
        part["pickThrough"] = True
    existing.append(part)
    known.add(name)

assert len({part["id"] for part in existing}) == len(existing)
index.write_text(json.dumps(existing, indent=2, ensure_ascii=False) + "\n")
print(f"Indexed {len(existing)} selectable structures.")
