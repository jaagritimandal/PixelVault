
import struct

MAGIC = b"PVLT"

MODE_CODES = {
    "sequential": 0,
    "kth": 1,
    "key": 2
}

CODE_MODES = {
    value: key for key, value in MODE_CODES.items()
}

HEADER_SIZE = 13
HEADER_BITS = HEADER_SIZE * 8


def create_header(mode: str, payload: bytes) -> bytes:
    if mode not in MODE_CODES:
        raise ValueError("Unknown embedding mode.")

    import zlib

    checksum = zlib.crc32(payload) & 0xFFFFFFFF

    return struct.pack(
        ">4sBII",
        MAGIC,
        MODE_CODES[mode],
        len(payload),
        checksum
    )


def parse_header(header_bytes: bytes) -> tuple:
    if len(header_bytes) != HEADER_SIZE:
        raise ValueError("Invalid header size.")

    magic, mode_code, length, checksum = struct.unpack(
        ">4sBII", header_bytes
    )

    if magic != MAGIC:
        raise ValueError("Not a PixelVault image.")

    if mode_code not in CODE_MODES:
        raise ValueError("Unknown embedding mode.")

    return CODE_MODES[mode_code], length, checksum
