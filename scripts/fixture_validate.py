"""ComfyUI validation route registered only in the CPU browser stage."""
from uuid import uuid4

from aiohttp import web
from server import PromptServer

NODE_CLASS_MAPPINGS = {}


@PromptServer.instance.routes.post("/face-swap-ci/validate")
async def validate_fixture(request):
    from execution import validate_prompt

    payload = await request.json()
    result = await validate_prompt(str(uuid4()), payload["prompt"], None)
    return web.json_response({"valid": result[0], "outputs": result[2], "errors": result[3]})
