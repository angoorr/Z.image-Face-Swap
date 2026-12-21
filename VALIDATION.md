# Validation

- The packaged workflow matches the supplied JSON byte-for-byte. The source check verifies the graph, model lock and dependency pins.
- All five locked Hugging Face files reported the expected SHA-256 in repository metadata and returned HTTP 206 with the expected total size in one-byte probes. These probes did not download the full weights. The installer verifies the full downloaded files before exposing them to ComfyUI.
- Two local HTTP installer tests exercised priority, slot reuse and up to 35 concurrent range requests under the 96-connection ceiling.
- Chromium opened and reopened the original workflow through the authenticated gateway. The pinned CPU ComfyUI server exposed every required node class and all five model entries. Its prompt validator accepted the workflow's default output using fixture filenames and synthetic pixels.
- The Linux image build, GHCR publication and first full-model CUDA render remain unverified. No RunPod was launched. The included GitHub Actions workflow builds the image and exports its exact platform image reference after the publish checks pass.
