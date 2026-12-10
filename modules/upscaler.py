from PIL import Image
from .._offline_memory import check_allocation
from ..usdu_utils import pil_bytes, resize_image, tensor_to_pil
from comfy_extras.nodes_upscale_model import ImageUpscaleWithModel
from . import shared

if (not hasattr(Image, 'Resampling')):  # For older versions of Pillow
    Image.Resampling = Image


class Upscaler:

    def upscale(self, img: Image, scale, selected_model: str = None):
        if scale == 1.0:
            return img
        if (shared.actual_upscaler is None):
            return resize_image(img, (img.width * scale, img.height * scale), Image.Resampling.LANCZOS, "Lanczos upscale")
        if "execute" in dir(ImageUpscaleWithModel):  
            # V3 schema: https://github.com/comfyanonymous/ComfyUI/pull/10149
            (upscaled,) = ImageUpscaleWithModel.execute(shared.actual_upscaler, shared.batch_as_tensor)
        else:
            (upscaled,) = ImageUpscaleWithModel().upscale(shared.actual_upscaler, shared.batch_as_tensor)
        check_allocation(len(upscaled) * pil_bytes((upscaled.shape[2], upscaled.shape[1])),
                         "cpu", "Ultimate SD Upscale convert model upscaled batch")
        shared.batch = [tensor_to_pil(upscaled, i) for i in range(len(upscaled))]
        return shared.batch[0]


class UpscalerData:
    name = ""
    data_path = ""

    def __init__(self):
        self.scaler = Upscaler()
