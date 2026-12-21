"""Fetch pinned archives and register workflow-specific upstream nodes."""
import ast
from concurrent.futures import ThreadPoolExecutor
import io
import json
from pathlib import Path
from zipfile import ZipFile

from pack_archives import get_archive, install_packs


SCOPED = {
    "ComfyUI_Swwan": (
        ("image_scale_by_aspect_ratio_v2.py", "layerstyle_utils.py"),
        "from .image_scale_by_aspect_ratio_v2 import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS\n",
    ),
    "public-aiorbust-nodes-pack": (
        ("nodes/metadata_bypass.py", "nodes/aiorbust_image_batch_loader.py",
         "js/aiorbust_image_batch_loader.js"),
        "from .nodes.aiorbust_image_batch_loader import NODE_CLASS_MAPPINGS as batch_nodes\n"
        "from .nodes.metadata_bypass import MetadataBypassNode\n"
        'NODE_CLASS_MAPPINGS = {**batch_nodes, "MetadataBypassNode": MetadataBypassNode}\n'
        'WEB_DIRECTORY = "./js"\n',
    ),
    "ComfyUI-RvTools_v2": (
        ("py/RvMSwitch_Any.py", "core/keys.py", "core/common.py", "core/logger.py"),
        "from .py.RvMSwitch_Any import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS\n",
    ),
}


def selected_class(source, name, omit_init=False):
    klass, = [node for node in ast.parse(source).body if isinstance(node, ast.ClassDef) and node.name == name]
    if omit_init:
        init, = [node for node in klass.body if isinstance(node, ast.FunctionDef) and node.name == "__init__"]
        if ast.unparse(init) != "def __init__(self):\n    self.WT = WAS_Tools_Class()":
            raise ValueError("WAS initializer has changed")
        if any(isinstance(node, ast.Attribute) and node.attr == "WT"
               for item in klass.body if item is not init for node in ast.walk(item)):
            raise ValueError("WAS helper is now used")
        klass.body.remove(init)
    return ast.unparse(klass)


def configure(packs, root, archive=get_archive):
    with ThreadPoolExecutor(max_workers=8) as pool:
        blobs = dict(zip((row["name"] for row in packs), pool.map(archive, packs)))
    for row in packs:
        name = row["name"]
        if name not in SCOPED and name not in {"was-node-suite-comfyui", "ComfyUI-Easy-Use"}:
            install_packs([row], root, lambda pack: blobs[pack["name"]])
            continue
        target = root / name
        target.mkdir(parents=True, exist_ok=True)
        with ZipFile(io.BytesIO(blobs[name])) as z:
            entries = {entry.split("/", 1)[1]: entry for entry in z.namelist() if "/" in entry}
            for license_name in ("LICENSE", "LICENSE.txt", "COPYING"):
                if license_name in entries:
                    (target / license_name).write_bytes(z.read(entries[license_name]))
            if name in SCOPED:
                paths, entry_point = SCOPED[name]
                for relative in paths:
                    destination = target / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(z.read(entries[relative]))
                if name == "ComfyUI-RvTools_v2":
                    (target / "core/__init__.py").write_text(
                        "from .keys import CATEGORY\nfrom .common import AnyType\n", encoding="utf-8")
            elif name == "was-node-suite-comfyui":
                selected = selected_class(z.read(entries["WAS_Node_Suite.py"]).decode("utf-8-sig"),
                                          "WAS_Mask_Combine", omit_init=True)
                entry_point = 'import torch\n\n' + selected + '\nNODE_CLASS_MAPPINGS = {"Masks Combine Regions": WAS_Mask_Combine}\n'
            else:
                selected = selected_class(z.read(entries["py/nodes/logic.py"]).decode("utf-8-sig"), "Int")
                entry_point = selected + '\nNODE_CLASS_MAPPINGS = {"easy int": Int}\n'
            (target / "__init__.py").write_text(entry_point, encoding="utf-8")


if __name__ == "__main__":
    configure(json.loads(Path("/tmp/packs.json").read_text()), Path("/opt/ComfyUI/custom_nodes"))
