# RunPod template settings

| Field | Value |
|---|---|
| Template name | Aiorbust LOKR Face Swap ZIT V2 |
| Template type | GPU Pod, Linux AMD64 |
| Container image | Exact image reference from `face-swap-runpod-image/runpod-image-reference.txt` |
| First GPU to validate | One NVIDIA L40S, 48 GB VRAM. This is a headroom recommendation for the BF16 generator, SAM and crop pipeline. The minimum GPU has not been measured. |
| CUDA | Choose a host with a driver compatible with CUDA 13.0 |
| Host RAM | Prefer at least 64 GB for the first run |
| Container disk | 100 GB |
| Volume disk | 0 GB |
| Network volume | None |
| HTTP ports | `8188,8888` |
| TCP ports | None |
| Start command | Leave blank to use the image entrypoint |
| ComfyUI login | User `admin` and secret `COMFYUI_PASSWORD` |
| JupyterLab login | Secret `JUPYTER_PASSWORD` |
| Optional private character | `CHARACTER_LORA_URL`, `HF_TOKEN` if required, optional `CHARACTER_LORA_FILENAME` and `CHARACTER_LORA_SHA256` |

Use an image-pull credential with package read permission when the GHCR image is private. No pull credential or live secrets are bundled. Copy useful outputs to durable storage before stopping or terminating the pod, because the template uses container-local storage.

[RunPod storage types](https://docs.runpod.io/pods/storage/types) · [NVIDIA L40S specifications](https://www.nvidia.com/en-us/data-center/l40s/) · [CUDA driver compatibility](https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html)
