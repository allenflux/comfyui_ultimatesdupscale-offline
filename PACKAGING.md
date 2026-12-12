# Private Registry packaging

This bundle is based on comfyui_ultimatesdupscale 1.7.2 by the original publisher `ssit`. The upstream repository and source history are available on [GitHub](https://github.com/ssitu/ComfyUI_UltimateSDUpscale).

The original Comfy Registry archive was `comfyui_ultimatesdupscale-1.7.2.zip` with SHA-256 `da26f141f1c6632176036778a0df81017e6be19525bc3345ab78a700b372192e`.

The private Registry ID is `comfyui_ultimatesdupscale-offline` and the publisher is `thirdparty`. The repository link points to the original project. The manifest declares an empty dependency list because all Python runtime imports are provided by ComfyUI, Python, or the bundled source. The upstream license is preserved in [LICENSE](LICENSE).

The original Ultimate Upscale script and its license are included under `repositories/ultimate_sd_upscale/`. This supplied copy is used on startup.

Source artifact: <https://cdn.comfy.org/ssit/comfyui_ultimatesdupscale/1.7.2/node.zip>.

The shipped Python source uses package-relative imports. The startup downloader
and changes to global Python module paths were removed. The included
GPL-3.0 Coyote-A Ultimate Upscale source is patched for package-relative
imports, with its license alongside it. GPU/CPU tensors, PIL, tqdm and
torchvision are provided by the ComfyUI runtime. Diffusion tiling requires a
locally available model and VAE. Optional model-based scaling needs a local
upscaler; the custom-sample node can use the included Lanczos branch.

Exact upstream Git commit: [c164c303c099b9b5d117d15f438604377432e8d2](https://github.com/ssitu/ComfyUI_UltimateSDUpscale/commit/c164c303c099b9b5d117d15f438604377432e8d2). The corresponding vendored Git submodule matches [2322caa480535b1011a1f9c18126d85ea444f146](https://github.com/Coyote-A/ultimate-upscale-for-automatic1111/commit/2322caa480535b1011a1f9c18126d85ea444f146). The official ZIP's files were compared with the Git blobs from both trees.

Private package modifications made on 2026-12-10. The ZIP carries the corresponding runtime source and both upstream GPL licenses.

## Offline acceptance for 1.7.2

- Platform: Linux x86_64 (Ubuntu 24.04), 3.12.3 (main, Nov 25 2026, 18:13:16) [GCC 13.3.0] 2.14.1+cpu glibc 2.39.
- Manager 4.6 and comfy-cli 1.29.0 rejected an incorrect ZIP digest and installed the validated artifact without pip, uv or node install hooks. The tool and application Python distributions were unchanged.
- ComfyUI registered the expected node IDs with external networking disabled.
- Representative workflow passed: model-free Lanczos image upscale.

## Private revision 1.7.3

Based on the published private 1.7.2 ZIP with SHA-256 `50904322adc4535c631471e9c2a80a80a0bced35e95d4e556c5a61ecf61cdd60`.
The node checks memory before creating its Pillow canvases, tile masks, composite images, RGB conversions, VAE input batches, and conditioning tensors. Device checks use the tensor's target processor. ComfyUI manages the VAE, upscaler model, and sampling allocations. The node releases shared image and upscaler references and restores model patch and progress state when processing ends or raises an error.

Maintenance repository: https://github.com/allenflux/comfyui_ultimatesdupscale-offline
Upstream repository: https://github.com/ssitu/ComfyUI_UltimateSDUpscale

## Memory acceptance

- Workflow checks ran without external network on Linux x86_64, Python 3.12 and PyTorch CPU.
- The real ComfyUI RAM guard accepted a request at its estimated budget and rejected a request one byte above the injected available RAM, before the guarded allocation. The next small workflow succeeded in the same service process.
- Probed guard: Ultimate SD Upscale prepare image batch (16384 bytes).
- Observed service and container metrics: cgroup_limit=2621440000 bytes, cgroup_peak=528748544 bytes, VmHWM:	  559748 kB, oom_kill_delta=0.
- CUDA budget refusal and CUDA OOM recovery were tested by injection. Physical CUDA peak memory and model-dependent inference were outside this test.
- Representative workflow passed: model-free Lanczos image upscale.

## Schema verification 1.7.4

The `comfy-nodes.json` records all 3 node IDs and their schemas as observed in the cached `comfyui:0.46.0-5090-test` Linux x86_64 image in CPU mode with no external networking and a 2.5 GiB memory limit. This revision adds the manifest.

## CPU guard compatibility 1.7.5

The package uses ComfyUI’s allocation preflight when available. If the ComfyUI version only exposes available memory, the CPU preflight uses `model_management.get_free_memory(cpu)` and keeps a 10% margin. The cached target image reports available memory within the container’s cgroup limit.
