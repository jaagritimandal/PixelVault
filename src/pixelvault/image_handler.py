
from pathlib import Path
from PIL import Image


def load_image(image_path: str) -> Image.Image:
    image = Image.open(image_path)
    return image.convert("RGB")


def image_to_channels(image: Image.Image) -> list[int]:
    channels = []

    for pixel in image.get_flattened_data():
        channels.extend(pixel)

    return channels


def channels_to_image(
    channels: list[int],
    width: int,
    height: int
) -> Image.Image:

    image = Image.new("RGB", (width, height))

    pixels = []

    for i in range(0, len(channels), 3):
        pixels.append(tuple(channels[i:i + 3]))

    image.putdata(pixels)
    return image


def save_image(image: Image.Image, output_path: str) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, format="PNG")
