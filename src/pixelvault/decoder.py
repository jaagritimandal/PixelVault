import struct
import zlib

from pixelvault.binary_utils import bits_to_bytes, bytes_to_text
from pixelvault.image_handler import load_image, image_to_channels
from pixelvault.header import HEADER_BITS, HEADER_SIZE, parse_header
from pixelvault.position_generator import generate_positions
from pixelvault.exceptions import (
    InvalidHeaderError,
    IntegrityError
)


def extract_bit(value: int) -> int:
    return value & 1


def decode_message(
    image_path: str,
    k: int | None = None,
    key: str | None = None
) -> str:

    image = load_image(image_path)
    channels = image_to_channels(image)

    if len(channels) < HEADER_BITS:
        raise InvalidHeaderError("Image is too small.")

    # Read the first 104 bits to recover the header.
    header_bits = [
        extract_bit(channels[i])
        for i in range(HEADER_BITS)
    ]

    try:
        header_bytes = bits_to_bytes(header_bits)
        mode, payload_length, expected_checksum = parse_header(
            header_bytes
        )
    except (ValueError, struct.error) as error:
        raise InvalidHeaderError(str(error)) from error

    payload_bit_count = payload_length * 8

    try:
        positions = generate_positions(
            len(channels),
            payload_bit_count,
            mode,
            k,
            key
        )
    except ValueError as error:
        raise IntegrityError(
            "Invalid decoding parameters or insufficient capacity."
        ) from error

    payload_bits = [
        extract_bit(channels[position])
        for position in positions
    ]

    payload = bits_to_bytes(payload_bits)

    actual_checksum = zlib.crc32(payload) & 0xFFFFFFFF

    if actual_checksum != expected_checksum:
        raise IntegrityError(
            "Message verification failed. Wrong key, wrong K, "
            "or corrupted image."
        )

    try:
        return bytes_to_text(payload)
    except UnicodeDecodeError as error:
        raise IntegrityError("Decoded data is not valid UTF-8.") from error
