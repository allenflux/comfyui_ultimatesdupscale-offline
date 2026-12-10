from contextlib import contextmanager
import logging

from .usdu_utils import guarded_cat, resize_region


logger = logging.getLogger(__name__)


@contextmanager
def crop_model_cond(
    model, crop_regions, init_size, canvas_size, tile_size, latent_crop=False
):
    """
    Context manager to crop model patches that may contain controlnet hints.

    Usage:
        with crop_model_cond(model, ...) as patched_model:
            # Use patched_model here
            ...
    """
    # Clone is probably not useful, since we have to manage patch state changes anyway due
    # to ComfyUI commit fe053ba
    patched_model = model.clone()
    patches = patched_model.model_options.get("transformer_options", {}).get(
        "patches", {}
    )
    applied_croppers = {}
    try:
        for module, module_patches in patches.items():
            for patch in module_patches:
                logger.debug("Processing patch %s in module %s", type(patch).__name__, module)
                if id(patch) in applied_croppers:
                    continue
                if type(patch).__name__ in ("DiffSynthCnetPatch", "ZImageControlPatch"):
                    cropper = ModelPatchCropper(patch)
                    applied_croppers[id(patch)] = cropper
                    cropper.crop(crop_regions, canvas_size, latent_crop)
        yield patched_model
    finally:
        # Restore original model
        for patch_id, cropper in applied_croppers.items():
            logger.debug(f"Restoring patch with id {patch_id}")
            cropper.restore()


class ModelPatchCropper:
    """
    Handles cropping of model patches that contains controlnet hints.
    Carries state for the original patch so that it can be restored after cropping.
    """

    def __init__(self, patch):
        self.patch = patch
        self.patch_class = type(patch).__name__
        required_attrs = (
            "image",
            "model_patch",
            "vae",
            "strength",
            "encoded_image",
            "encoded_image_size",
        )
        missing_attrs = [attr for attr in required_attrs if not hasattr(patch, attr)]
        assert not missing_attrs, (
            f"{self.patch_class} is missing required attributes: {', '.join(missing_attrs)}"
        )
        # The crop builds new tensors and rebinds patch fields. Keep the original
        # objects for restoration, avoiding full-size GPU copies.
        self.original_state = vars(patch).copy()

    def restore(self):
        state = vars(self.patch)
        state.clear()
        state.update(self.original_state)

    def crop(self, crop_regions, canvas_size, latent_crop=True):
        """
        Crop controlnet patch images and latents.

        Args:
            patch: The controlnet patch (ZImageControlPatch or DiffSynthCnetPatch)
            crop_regions: List of (x1, y1, x2, y2) crop coordinates for each tile in the batch
            canvas_size: (width, height) of the canvas
            latent_crop: If True, crop the encoded latent directly without re-encoding.
                        If False, crop pixel image and re-encode via VAE.
        """
        patch = self.patch
        patch_class = self.patch_class

        # Normalize to list of regions
        if not isinstance(crop_regions, list):
            crop_regions = [crop_regions]

        # Crop the pixel space image
        assert len(patch.image.shape) == 4, (
            f"Expected image to have 4 dimensions (b, h, w, c), got {patch.image.shape}"
        )

        # Calculate crop region relative to image size (image is [b, h, w, c])
        image_size = (patch.image.shape[2], patch.image.shape[1])  # (w, h)

        # Crop and collect for each region
        cropped_images = []
        for crop_region in crop_regions:
            resized_crop = resize_region(crop_region, canvas_size, image_size)
            x1, y1, x2, y2 = resized_crop
            cropped_image = patch.image[:, y1:y2, x1:x2, :]
            cropped_images.append(cropped_image)

        # Concatenate all cropped images along the batch dimension

        concatenated_image = guarded_cat(cropped_images, "assemble model patch images")
        logger.debug(
            f"Cropped {patch_class} image from {patch.image.shape} to {concatenated_image.shape}"
        )
        patch.image = concatenated_image
        patch.encoded_image_size = (
            concatenated_image.shape[1],
            concatenated_image.shape[2],
        )

        if latent_crop:
            # Crop the encoded latent directly without re-encoding
            downscale_ratio = patch.vae.spacial_compression_encode()
            # encoded_image is [b, c, h, w] and encoded_image_size is (h, w) in pixel space
            assert len(patch.encoded_image.shape) == 4, (
                f"Expected encoded_image to have 4 dimensions (b, c, h, w), got {patch.encoded_image.shape}"
            )

            # Crop and collect latents for each region
            cropped_latents = []
            for crop_region in crop_regions:
                resized_crop = resize_region(crop_region, canvas_size, image_size)
                # Convert pixel crop to latent space crop
                x1, y1, x2, y2 = tuple(x // downscale_ratio for x in resized_crop)
                cropped_latent = patch.encoded_image[:, :, y1:y2, x1:x2]
                cropped_latents.append(cropped_latent)

            # Concatenate all cropped latents along the batch dimension
            # and update the patch with cropped latent
            patch.encoded_image = guarded_cat(cropped_latents, "assemble model patch latents")
        else:
            # Re-encode the cropped image by calling __init__
            # This will encode the cropped_image and update encoded_image/encoded_image_size
            reencode_options = {"mask": patch.mask}
            if hasattr(patch, "sigma_range"):
                reencode_options["sigma_range"] = patch.sigma_range
            if patch_class == "ZImageControlPatch":
                reencode_options["inpaint_image"] = patch.inpaint_image
            patch.__init__(
                patch.model_patch,
                patch.vae,
                concatenated_image,
                patch.strength,
                **reencode_options,
            )

        return self
