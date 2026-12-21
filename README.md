# Aiorbust LOKR Face Swap ZIT V2 for RunPod

The source workflow ships byte-for-byte as `workflows/Original.json`. It keeps the supplied Z-Image Turbo BF16 model, both native SAM 3.1 detector branches, mask combination, the original crop and stitch settings, and the saved character weight and prompt. The batch loader starts bypassed just as in the input workflow. See [RunPod settings](RUNPOD_SETTINGS.md) and the [asset ledger](ASSETS.md).

## Build and launch

1. Extract this ZIP into a GitHub repository root, including the dotfiles and `.github` directory. Push to `main` for validation.
2. In GitHub Actions, run **Aiorbust Face Swap ZIT image validation** with **publish_candidate** checked. The job verifies the source, exports fresh CPU browser evidence, checks the runtime, probes the OCI layer ranges and pulls the exact platform manifest before emitting an image reference.
3. Use `runpod-image-reference.txt` from the **face-swap-runpod-image** artifact as the image field in the RunPod template. Give RunPod read access to the package if you keep it private. Set the ports and credentials from the settings sheet.
4. Open ComfyUI on port **8188** and JupyterLab on **8888**. Wait for **TEMPLATE READY (inside Pod)**. Upload a source photo and select it on **Load Image #21**, or upload it as `jenna_013.jpeg` to match the original loader value. The original photo was not supplied. For the optional batch path, clear the old image list and upload your own files before enabling the batch group.

The public model sources need no HF token. An optional `CHARACTER_LORA_URL` can add a separate authorized character weight. Supply `HF_TOKEN` as a Pod secret for a private source, then select the downloaded LoKr in #25 and adjust the trigger in #42. The fixed Sally source in the manifest is the audit's third-party copy. The original workflow does not contain a digest proving it is the same training artifact.

## Startup and validation

The image uses the pinned CUDA base, one OS layer, four balanced runtime payloads, and one release overlay. The publisher requests **OCI zstd level 10** and measures the actual platform manifest. The CPU browser tools and fixture weights are outside the production image.

The installer starts alongside the two services. It queues the five fixed files immediately, prioritizes the diffusion model, text encoder and SAM 3.1 when requests compete, and lets any eligible transfer take a free slot. There are **33 fixed ranges**, or up to **35 with one optional character**, below the **96-connection ceiling**. Downloads resume at the last valid byte and are published after their full SHA-256 and format checks. A failed installer leaves the authenticated web services available and the Ready marker unset.

The pinned weight payload is **22,478,301,868 bytes**. If image preparation and UI readiness take three minutes, downloading all fixed weights in the remaining seven minutes requires about **54 MB/s** averaged across all transfers, plus final file verification. This is a planning estimate. RunPod host cache, storage, registry throughput, and weight-provider throughput determine actual startup.

The deployment's first full-model GPU render is the acceptance check for the supplied crop/stitch and mask behavior. The preflight uses filenames and synthetic test pixels and validates the graph without running GPU inference.

[RunPod custom Pod templates](https://docs.runpod.io/pods/templates/create-custom-template) · [Docker compression options](https://docs.docker.com/build/exporters/#compression)
