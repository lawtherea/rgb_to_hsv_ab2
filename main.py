from PIL import Image
import numpy as np
import cv2


def load_rgb_image(file_path):
    image = Image.open(file_path).convert("RGB")
    return np.array(image)


def convert_rgb_to_hsv(rgb_image):
    return cv2.cvtColor(rgb_image, cv2.COLOR_RGB2HSV)


def apply_hsv_adjustments(hsv_image, hue_shift=0, saturation_percent=100, value_percent=100):
    """
    Applies adjustments to the HSV channels.

    hue_shift:
        In OpenCV, H ranges from 0 to 179.

    saturation_percent:
        porcentagem da saturação.
        100 keeps it unchanged, less than 100 reduces it, greater than 100 increases it.

    value_percent:
        porcentagem do brilho/valor.
        100 keeps it unchanged, less than 100 darkens it, greater than 100 brightens it.
    """
    hsv = hsv_image.copy()

    hsv[:, :, 0] = (
        (hsv[:, :, 0].astype(np.int16) + hue_shift) % 180
    ).astype(np.uint8)

    hsv[:, :, 1] = np.clip(
        hsv[:, :, 1].astype(np.float32) * (saturation_percent / 100),
        0,
        255
    ).astype(np.uint8)

    hsv[:, :, 2] = np.clip(
        hsv[:, :, 2].astype(np.float32) * (value_percent / 100),
        0,
        255
    ).astype(np.uint8)

    return hsv


def convert_hsv_to_rgb(hsv_image):
    """
    Converts an HSV image back to RGB,
    so that it can be displayed correctly in the interface.
    """
    return cv2.cvtColor(hsv_image, cv2.COLOR_HSV2RGB)


def get_hue_range(hsv_image):
    """
    Returns the minimum and maximum Hue values found in the image.
    """
    h_min = int(hsv_image[:, :, 0].min())
    h_max = int(hsv_image[:, :, 0].max())

    return h_min, h_max


def save_rgb_image(rgb_image, file_path):
    """
    Saves the generated RGB image.
    """
    image = Image.fromarray(rgb_image)
    image.save(file_path)