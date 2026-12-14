# ComfyUI UltimateSDUpscale

先放大图像，再将画面分块重绘并处理接缝。已经达到目标尺寸时，可用 UltimateSDUpscaleNoUpscale 直接细化现有画面，也可接入自定义采样流程。

[节点索引](#catalog)　·　[打包说明](PACKAGING.md)　·　[许可协议](LICENSE)　·　[原版说明](#original)

## 使用示例

```mermaid
flowchart LR
    A["选择原图和放大模型"] --> B["设定放大倍率"] --> C["按图块重绘细节"] --> D["放大检查拼接边缘"]
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style C fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style D fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

## 安装与定位

接口参考版本 **1.7.5**　·　**3** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

在已配置对应 Registry 的 ComfyUI 环境中，使用以下命令安装指定版本。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui_ultimatesdupscale-offline@1.7.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Ultimate SD Upscale**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。蓝色表示必填项，橙色表示可选项，绿色表示输出。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Ultimate SD Upscale](#node-1) | `UltimateSDUpscale` | 26 / 0 | `IMAGE` |
| [Ultimate SD Upscale (Custom Sample)](#node-2) | `UltimateSDUpscaleCustomSample` | 25 / 3 | `IMAGE` |
| [Ultimate SD Upscale (No Upscale)](#node-3) | `UltimateSDUpscaleNoUpscale` | 24 / 0 | `IMAGE` |

<a name="node-1"></a>

### Ultimate SD Upscale

工作流标识 `UltimateSDUpscale`　·　菜单 `image/upscaling`

```mermaid
flowchart LR
    N["Ultimate SD Upscale"]
    A["batch_size · INT<br/>cfg · FLOAT<br/>denoise · FLOAT<br/>force_uniform_tiles · BOOLEAN<br/>另有 22 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

<a name="node-2"></a>

### Ultimate SD Upscale (Custom Sample)

工作流标识 `UltimateSDUpscaleCustomSample`　·　菜单 `image/upscaling`

```mermaid
flowchart LR
    N["Ultimate SD Upscale (Custom Sample)"]
    A["batch_size · INT<br/>cfg · FLOAT<br/>denoise · FLOAT<br/>force_uniform_tiles · BOOLEAN<br/>另有 21 项"] -->|必填| N
    B["custom_sampler · SAMPLER<br/>custom_sigmas · SIGMAS<br/>upscale_model · UPSCALE_MODEL"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

<a name="node-3"></a>

### Ultimate SD Upscale (No Upscale)

工作流标识 `UltimateSDUpscaleNoUpscale`　·　菜单 `image/upscaling`

```mermaid
flowchart LR
    N["Ultimate SD Upscale (No Upscale)"]
    A["batch_size · INT<br/>cfg · FLOAT<br/>denoise · FLOAT<br/>force_uniform_tiles · BOOLEAN<br/>另有 20 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

<a name="original"></a>

## 原版说明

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
