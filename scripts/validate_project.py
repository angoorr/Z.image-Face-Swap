from hashlib import sha256
import json
from pathlib import Path
import sys

from graph_contract import layout

root = Path(__file__).resolve().parents[1]
raw = (root/"workflows/Original.json").read_bytes()
audit = json.loads((root/"manifest/graph-audit.json").read_bytes())["Original"]
assert sha256(raw).hexdigest() == audit["sha256"] == "8dbc7219bcac871d819ada617b73e954d3e7b377143a5415a2c6f67d9a89dc37"
graph = json.loads(raw)
nodes = {n["id"]: n for n in graph["nodes"]}
assert len(nodes) == audit["nodes"] == 32 and len(graph["links"]) == audit["links"] == 44
assert nodes[63]["mode"] == 4 and nodes[21]["widgets_values"][0] == "jenna_013.jpeg"
layout(graph)
packs = json.loads((root/"manifest/packs.json").read_bytes())
assets = json.loads((root/"manifest/assets.lock.json").read_bytes())
assert len(packs) == len({p["name"] for p in packs}) == 8
assert len(assets) == len({a["destination"] for a in assets}) == 5
for asset in assets:
    assert len(bytes.fromhex(asset["sha256"])) == 32 and asset["bytes"] > 0
    assert asset["urls"] == asset["anonymous_urls"]
    assert asset["urls"][0].startswith("https://huggingface.co/")
    assert Path(asset["destination"]).name == nodes[asset["nodes"][0]]["widgets_values"][0]
assert sum(a["parallel_ranges"] for a in assets) == 33
assert "workflows/Original.json -text" in (root/".gitattributes").read_text()
print(f"Verified input workflow and {len(packs)} pinned packs, {sum(a['bytes'] for a in assets):,} model bytes, 33 fixed ranges")
