
from pixelvault.binary_utils import text_to_bytes, bytes_to_bits
from pixelvault.image_handler import (
    load_image,
    image_to_channels,
    channels_to_image,
    save_image
)
from pixelvault.header import create_header, HEADER_BITS
from pixelvault.position_generator import generate_positions
from pixelvault.exceptions import CapacityError


def embed_bit(value: int, bit: int) -> int:
    return (value & 254) | bit


def encode_message(
    input_path: str,
    output_path: str,
    message: str,
    mode: str = "sequential",
    k: int | None = None,
    key: str | None = None
) -> None:

    image = load_image(input_path)

    width, height = image.size

    channels = image_to_channels(image)

    payload = text_to_bytes(message)
    payload_bits = bytes_to_bits(payload)

    header = create_header(mode, payload)
    header_bits = bytes_to_bits(header)

    if len(channels) < HEADER_BITS:
        raise CapacityError("Image is too small for a header.")

    try:
        positions = generate_positions(
            len(channels),
            len(payload_bits),
            mode,
            k,
            key
        )
    except ValueError as error:
        raise CapacityError(str(error)) from error

    # Embed the header sequentially.
    for i, bit in enumerate(header_bits):
        channels[i] = embed_bit(channels[i], bit)

    # Embed the message using the chosen strategy.
    for position, bit in zip(positions, payload_bits):
        channels[position] = embed_bit(channels[position], bit)

    encoded_image = channels_to_image(
        channels,
        width,
        height
    )

    save_image(encoded_image, output_path)
