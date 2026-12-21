# Model and node ledger

Each model's pinned Hugging Face revision advertised the locked SHA-256 and exact size. Anonymous range probes returned HTTP 206 with the exact Content-Range. The installer verifies the complete file when it downloads.

| Node | Destination under models/ | Bytes | Ranges | Source |
| --- | --- | ---: | ---: | --- |
| #22 | `diffusion_models/z_image_turbo_bf16.safetensors` | 12,309,866,400 | 12 | [Pinned file](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/diffusion_models/z_image_turbo_bf16.safetensors) |
| #23 | `vae/ae.safetensors` | 335,304,388 | 4 | [Pinned file](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/vae/ae.safetensors) |
| #24 | `text_encoders/qwen_3_4b.safetensors` | 8,044,982,048 | 10 | [Pinned file](https://huggingface.co/Comfy-Org/Z-Image-Turbo/resolve/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/text_encoders/qwen_3_4b.safetensors) |
| #25 | `loras/Sally_Lokr.safetensors` | 42,602,184 | 1 | [Pinned file](https://huggingface.co/dci05049/z-image-lora/resolve/d71119b52f7342c65915da93df848a03e5487cb3/Sally_Lokr.safetensors) |
| #28 | `checkpoints/sam3.1_multiplex_fp16.safetensors` | 1,745,546,848 | 6 | [Pinned file](https://huggingface.co/Comfy-Org/sam3.1/resolve/7bb8374780a725b4353ed31f3a9395c9742b5621/checkpoints/sam3.1_multiplex_fp16.safetensors) |

The complete digests are in [assets.lock.json](manifest/assets.lock.json).

## Custom nodes

| Pack | Node IDs | Pinned source |
| --- | --- | --- |
| ComfyUI_Swwan | #38 | [`789eff2faf2f24bdcf00a6a5959f04e634bf5ad2`](https://github.com/aining2022/ComfyUI_Swwan/tree/789eff2faf2f24bdcf00a6a5959f04e634bf5ad2) |
| public-aiorbust-nodes-pack | #56, #63 | [`b28772bda9d0a33beeec5d97a5bc3067116ca218`](https://github.com/aiorbust-jy/public-aiorbust-nodes-pack/tree/b28772bda9d0a33beeec5d97a5bc3067116ca218) |
| ComfyUI-Inpaint-CropAndStitch | #34, #35 | [`6005efc02f7745649118edd89cdd084c2b9bd3ae`](https://github.com/lquesada/ComfyUI-Inpaint-CropAndStitch/tree/6005efc02f7745649118edd89cdd084c2b9bd3ae) |
| ComfyUI-KJNodes | #32, #43 | [`1.4.7`](https://cdn.comfy.org/kijai/comfyui-kjnodes/1.4.7/node.zip) |
| ComfyUI-RvTools_v2 | #64 | [`d3f7e8beb477dff6c0fac44b298ab74ac433d93e`](https://github.com/r-vage/ComfyUI-RvTools_v2/tree/d3f7e8beb477dff6c0fac44b298ab74ac433d93e) |
| was-node-suite-comfyui | #47 | [`afeee09ba44e713ec52a413ac6b105fd06b2d356`](https://github.com/ltdrdata/was-node-suite-comfyui/tree/afeee09ba44e713ec52a413ac6b105fd06b2d356) |
| rgthree-comfy | #65, #37 | [`d7297b42f0fa78bec1c0411478f887423c249502`](https://github.com/rgthree/rgthree-comfy/tree/d7297b42f0fa78bec1c0411478f887423c249502) |
| ComfyUI-Easy-Use | #27 | [`00c69fc8163478edfd25b12e758b561d66107054`](https://github.com/yolain/ComfyUI-Easy-Use/tree/00c69fc8163478edfd25b12e758b561d66107054) |

ComfyUI core is pinned at [914894e84ba3cf23011d29307f9b5b9c28f9768b](https://github.com/Comfy-Org/ComfyUI/tree/914894e84ba3cf23011d29307f9b5b9c28f9768b). It supplies SAM3_Detect and the standard loaders.

Swwan, Public Aiorbust and RvTools register only the source modules this graph needs. The Aiorbust batch frontend ships with its backend. The WAS mask combiner and Easy Use integer node are extracted from their pinned sources with their upstream licenses. The WAS wrapper omits an initializer that only constructs an unused helper. Its mask selection, summing and clamp code is unchanged. This avoids unrelated WAS startup installs and optional dependencies. Inpaint Crop & Stitch, KJNodes and rgthree use their pinned packs. KJNodes 1.4.7, Inpaint 3.0.20, and the pinned rgthree/Aiorbust/RvTools commits are compatibility selections where the graph's recorded historical revision was unresolved. The startup stack includes one headless OpenCV provider.
