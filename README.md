# Ultimate SD Upscale

简体中文 · [English](README.en.md)

## 简介

先放大图像，再将画面分块重绘并处理接缝。

**主要功能**

- 支持先放大再分块重绘，也可按原尺寸重绘
- 分别调节接缝修复的宽度、降噪强度和蒙版模糊程度
- 可接入自定义采样器

<details>
<summary>常用参数的可选值</summary>

- [Ultimate SD Upscale](#node-1) · `mode_type`  
  `Linear` · `Chess` · `None`
- [Ultimate SD Upscale](#node-1) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`
- [Ultimate SD Upscale](#node-1) · `seam_fix_mode`  
  `None` · `Band Pass` · `Half Tile` · `Half Tile + Intersections`

</details>

<a name="catalog"></a>

[查看全部 3 个节点及接线图](#ports)

## 示例

<details>
<summary>分块放大并修复接缝</summary>

相关节点　[Ultimate SD Upscale](#node-1)

![分块放大并修复接缝](docs-cn/art/workflow.svg)

![Ultimate SD Upscale 接线图](docs-cn/art/node-001.svg)

</details>

<details>
<summary>将白狮特写分块放大两倍</summary>

![将白狮特写分块放大两倍](example_workflows/basic-usdu.jpg)

</details>

## ComfyUI 工作流

在画布上添加 [Ultimate SD Upscale](#node-1)。

先放大图像，再按图块重绘纹理并融合接缝。如果原图已达到目标尺寸，可以直接细化各图块，重点检查接缝处的纹理是否自然。

[将白狮特写分块放大两倍 · JSON](example_workflows/basic-usdu.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui_ultimatesdupscale-offline@1.7.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Ultimate SD Upscale`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

<a name="ports"></a>

## 参数与接线图

<a name="node-1"></a>

<details>
<summary>Ultimate SD Upscale</summary>

工作流标识 `UltimateSDUpscale`　·　菜单 `image/upscaling`

![Ultimate SD Upscale · 接线图](docs-cn/art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `force_uniform_tiles` | `BOOLEAN` | 布尔值 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `mode_type` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seam_fix_mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `seam_fix_mode` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_padding` | `INT` | 0 ～ 8192 |
| 必填 | `seam_fix_width` | `INT` | 0 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `tile_height` | `INT` | 64 ～ 8192 |
| 必填 | `tile_padding` | `INT` | 0 ～ 8192 |
| 必填 | `tile_width` | `INT` | 64 ～ 8192 |
| 必填 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 必填 | `upscale_by` | `FLOAT` | 0.05 ～ 4 |
| 必填 | `upscale_model` | `UPSCALE_MODEL` | — |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

</details>

<a name="node-2"></a>

<details>
<summary>Ultimate SD Upscale (Custom Sample)</summary>

工作流标识 `UltimateSDUpscaleCustomSample`　·　菜单 `image/upscaling`

![Ultimate SD Upscale (Custom Sample) · 接线图](docs-cn/art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `force_uniform_tiles` | `BOOLEAN` | 布尔值 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `mode_type` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seam_fix_mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `seam_fix_mode` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_padding` | `INT` | 0 ～ 8192 |
| 必填 | `seam_fix_width` | `INT` | 0 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `tile_height` | `INT` | 64 ～ 8192 |
| 必填 | `tile_padding` | `INT` | 0 ～ 8192 |
| 必填 | `tile_width` | `INT` | 64 ～ 8192 |
| 必填 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 必填 | `upscale_by` | `FLOAT` | 0.05 ～ 4 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `custom_sampler` | `SAMPLER` | 采样器 |
| 可选 | `custom_sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `upscale_model` | `UPSCALE_MODEL` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

</details>

<a name="node-3"></a>

<details>
<summary>Ultimate SD Upscale (No Upscale)</summary>

工作流标识 `UltimateSDUpscaleNoUpscale`　·　菜单 `image/upscaling`

![Ultimate SD Upscale (No Upscale) · 接线图](docs-cn/art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `force_uniform_tiles` | `BOOLEAN` | 布尔值 |
| 必填 | `mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `mode_type` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seam_fix_mask_blur` | `INT` | 0 ～ 64 |
| 必填 | `seam_fix_mode` | `COMBO` | 下拉选项 |
| 必填 | `seam_fix_padding` | `INT` | 0 ～ 8192 |
| 必填 | `seam_fix_width` | `INT` | 0 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `tile_height` | `INT` | 64 ～ 8192 |
| 必填 | `tile_padding` | `INT` | 0 ～ 8192 |
| 必填 | `tile_width` | `INT` | 64 ～ 8192 |
| 必填 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 必填 | `upscaled_image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

</details>

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# ComfyUI_UltimateSDUpscale

[ComfyUI](https://github.com/comfyanonymous/ComfyUI) nodes for performing the image-to-image diffusion process on large images in tiles. This approach improves the details that is commonly found on upscaled images while reducing hardware requirements and maintaining an image size that the diffusion model is trained on.

## Installation


### Using Git
1. Git must be installed on your system. Verify by running `git -v` in a terminal.
2. Enter the following command from the terminal starting in ComfyUI/custom_nodes/
    ```
    git clone https://github.com/ssitu/ComfyUI_UltimateSDUpscale
    ```

### ComfyUI Manager
1. [ComfyUI Manager](https://github.com/Comfy-Org/ComfyUI-Manager) must be installed.
2. After launching ComfyUI, open ComfyUI Manager and select the "Custom Nodes Manager" option.
3. Search for "UltimateSDUpscale" and install the node. Select latest for the most up-to-date version.
4. Follow any prompts to restart ComfyUI.

### comfy-cli

1. [comfy-cli](https://github.com/Comfy-Org/comfy-cli) must be installed.
2. Run this command from the terminal: `comfy node install comfyui_ultimatesdupscale`

### Manual Download
1. Download the zip file from https://registry.comfy.org/nodes/comfyui_ultimatesdupscale to select the version you want, or obtain the current nightly version by clicking the green "Code" button on the GitHub repository page and selecting "Download ZIP".
2. Create a new folder in the `ComfyUI/custom_nodes/` directory to hold the extracted files (e.g. `ComfyUI/custom_nodes/ComfyUI_UltimateSDUpscale`).
3. Extract the contents of the zip file into the `ComfyUI/custom_nodes/ComfyUI_UltimateSDUpscale` folder.


## Usage

Nodes can be found in the node menu under `image/upscaling`.

Documentation for the nodes can be found in the [`js/docs/`](js/docs/) folder, or viewed within the application by right-clicking the relevant node and selecting the info icon.

Details about most of the parameters can be found [here](https://github.com/Coyote-A/ultimate-upscale-for-automatic1111/wiki/FAQ#parameters-descriptions).

Example workflows can be found in the [`example_workflows/`](example_workflows/) folder. You can also find them in the ComfyUI application under the Templates menu, scroll down the left sidebar to find the Extensions section, then selecting this repository.

## References
* Ultimate Stable Diffusion Upscale script for the Automatic1111 Web UI: https://github.com/Coyote-A/ultimate-upscale-for-automatic1111
* ComfyUI: https://github.com/comfyanonymous/ComfyUI

</details>
