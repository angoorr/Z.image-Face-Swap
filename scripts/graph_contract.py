"""Checks that the editor can round-trip and queue the recorded face-swap graph."""

BUNDLE_SHA256 = "b6f9a241e34fe407a2b57f549bb5bed41b973f930ed3e61603083835b3385f72"


def layout(graph):
    nodes = {node["id"]: node for node in graph["nodes"]}
    edges = {
        (a, nodes[a]["outputs"][out]["name"], b, nodes[b]["inputs"][inp]["name"])
        for _, a, out, b, inp, _ in graph["links"]
    }
    return {i: (n["type"], n["mode"]) for i,n in nodes.items()}, edges


def representation_differences(source, actual):
    try:
        assert layout(source) == layout(actual)
    except (KeyError, IndexError, AssertionError) as error:
        return [{"path":"workflow","change":"graph changed","detail":str(error)}]
    return []


def check_presentation(source, actual):
    saved = {str(node["id"]): node for node in source["nodes"]}
    seen = {str(node["id"]): node for node in actual}
    assert seen.keys() == saved.keys()
    for key, node in seen.items():
        assert node["pos"] == saved[key]["pos"], key


def check_prompt(source, compiled):
    required = {node["id"]: node for node in source["nodes"]}
    for id_, field in ((22,"unet_name"),(23,"vae_name"),(24,"clip_name"),(25,"lora_name"),(28,"ckpt_name")):
        assert compiled[str(id_)]["inputs"][field] == required[id_]["widgets_values"][0], id_
    assert compiled["24"]["inputs"]["type"] == "lumina2"
    assert compiled["42"]["inputs"]["text"] == required[42]["widgets_values"][0]
    assert compiled["21"]["inputs"]["image"] == "jenna_013.jpeg"
    assert "63" not in compiled
    for node_id in ("31", "33"):
        assert compiled[node_id]["class_type"] == "SAM3_Detect"
    assert compiled["34"]["class_type"] == "InpaintCropImproved"
    assert compiled["35"]["class_type"] == "InpaintStitchImproved"
    assert compiled["55"]["inputs"]["images"] == ["56",0]
    assert compiled["56"]["inputs"]["images"] == ["35",0]
    sample = compiled["45"]["inputs"]
    assert (sample["steps"],sample["cfg"],sample["sampler_name"],sample["scheduler"],sample["denoise"]) == (
        10,1.7,"euler_ancestral","beta",0.51,
    )
