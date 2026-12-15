# Ultimate SD Upscale

[简体中文](README.md) · English

## About

Upscale an image, redraw individual tiles, and blend their seams. A separate refinement node works on images already at the desired size.

**Features**

- Tiled redraw at the original or upscaled resolution
- Independent seam width, denoising and mask blur controls
- Support for custom samplers

<details>
<summary>Supported options for common parameters</summary>

- [Ultimate SD Upscale](#node-1) · `mode_type`  
  `Linear` · `Chess` · `None`
- [Ultimate SD Upscale](#node-1) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`
- [Ultimate SD Upscale](#node-1) · `seam_fix_mode`  
  `None` · `Band Pass` · `Half Tile` · `Half Tile + Intersections`

</details>

<a name="catalog"></a>

[Browse all 3 nodes and wiring diagrams](#ports)

## Examples

<details>
<summary>Upscale tiles and refine seams</summary>

Nodes · [Ultimate SD Upscale](#node-1)

![Upscale tiles and refine seams (Chinese diagram)](docs-cn/art/workflow.svg)

![Ultimate SD Upscale wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Upscale a lion portrait 2× with tiled sampling</summary>

![Upscale a lion portrait 2× with tiled sampling](example_workflows/basic-usdu.jpg)

</details>

## ComfyUI workflow

Start with [Ultimate SD Upscale](#node-1).

1. Choose an image and upscaler.
2. Set the scale factor.
3. Refine individual tiles.
4. Zoom in to inspect seams.

[Upscale a lion portrait 2× with tiled sampling · JSON](example_workflows/basic-usdu.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui_ultimatesdupscale-offline@1.7.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Ultimate SD Upscale`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

<a name="ports"></a>

## Parameters and wiring

<a name="node-1"></a>

<details>
<summary>Ultimate SD Upscale</summary>

Workflow ID `UltimateSDUpscale` · Menu `image/upscaling`

![Ultimate SD Upscale · wiring diagram](docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `force_uniform_tiles` | `BOOLEAN` | Boolean |
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask_blur` | `INT` | 0 to 64 |
| Required | `mode_type` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seam_fix_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seam_fix_mask_blur` | `INT` | 0 to 64 |
| Required | `seam_fix_mode` | `COMBO` | Dropdown |
| Required | `seam_fix_padding` | `INT` | 0 to 8192 |
| Required | `seam_fix_width` | `INT` | 0 to 8192 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `tile_height` | `INT` | 64 to 8192 |
| Required | `tile_padding` | `INT` | 0 to 8192 |
| Required | `tile_width` | `INT` | 64 to 8192 |
| Required | `tiled_decode` | `BOOLEAN` | Boolean |
| Required | `upscale_by` | `FLOAT` | 0.05 to 4 |
| Required | `upscale_model` | `UPSCALE_MODEL` | — |
| Required | `vae` | `VAE` | VAE |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

</details>

<a name="node-2"></a>

<details>
<summary>Ultimate SD Upscale (Custom Sample)</summary>

Workflow ID `UltimateSDUpscaleCustomSample` · Menu `image/upscaling`

![Ultimate SD Upscale (Custom Sample) · wiring diagram](docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `force_uniform_tiles` | `BOOLEAN` | Boolean |
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask_blur` | `INT` | 0 to 64 |
| Required | `mode_type` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seam_fix_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seam_fix_mask_blur` | `INT` | 0 to 64 |
| Required | `seam_fix_mode` | `COMBO` | Dropdown |
| Required | `seam_fix_padding` | `INT` | 0 to 8192 |
| Required | `seam_fix_width` | `INT` | 0 to 8192 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `tile_height` | `INT` | 64 to 8192 |
| Required | `tile_padding` | `INT` | 0 to 8192 |
| Required | `tile_width` | `INT` | 64 to 8192 |
| Required | `tiled_decode` | `BOOLEAN` | Boolean |
| Required | `upscale_by` | `FLOAT` | 0.05 to 4 |
| Required | `vae` | `VAE` | VAE |
| Optional | `custom_sampler` | `SAMPLER` | Sampler |
| Optional | `custom_sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `upscale_model` | `UPSCALE_MODEL` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

</details>

<a name="node-3"></a>

<details>
<summary>Ultimate SD Upscale (No Upscale)</summary>

Workflow ID `UltimateSDUpscaleNoUpscale` · Menu `image/upscaling`

![Ultimate SD Upscale (No Upscale) · wiring diagram](docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `force_uniform_tiles` | `BOOLEAN` | Boolean |
| Required | `mask_blur` | `INT` | 0 to 64 |
| Required | `mode_type` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seam_fix_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seam_fix_mask_blur` | `INT` | 0 to 64 |
| Required | `seam_fix_mode` | `COMBO` | Dropdown |
| Required | `seam_fix_padding` | `INT` | 0 to 8192 |
| Required | `seam_fix_width` | `INT` | 0 to 8192 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `tile_height` | `INT` | 64 to 8192 |
| Required | `tile_padding` | `INT` | 0 to 8192 |
| Required | `tile_width` | `INT` | 64 to 8192 |
| Required | `tiled_decode` | `BOOLEAN` | Boolean |
| Required | `upscaled_image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

</details>

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
