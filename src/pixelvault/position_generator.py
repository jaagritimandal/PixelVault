
import hashlib
import random

from pixelvault.header import HEADER_BITS


def generate_positions(
    total_channels: int,
    bit_count: int,
    mode: str,
    k: int | None = None,
    key: str | None = None
) -> list[int]:

    if bit_count < 0:
        raise ValueError("Bit count cannot be negative.")

    available = range(HEADER_BITS, total_channels)

    if mode == "sequential":
        if bit_count > len(available):
            raise ValueError("Not enough image capacity.")

        return list(range(
            HEADER_BITS,
            HEADER_BITS + bit_count
        ))

    elif mode == "kth":
        if k is None or k < 1:
            raise ValueError("K must be a positive integer.")

        positions = list(available)[::k]

        if len(positions) < bit_count:
            raise ValueError("Not enough image capacity.")

        return positions[:bit_count]

    elif mode == "key":
        if not key:
            raise ValueError("A non-empty key is required.")

        if bit_count > len(available):
            raise ValueError("Not enough image capacity.")

        seed_bytes = hashlib.sha256(
            key.encode("utf-8")
        ).digest()

        seed = int.from_bytes(seed_bytes, "big")

        generator = random.Random(seed)

        return generator.sample(
            range(HEADER_BITS, total_channels),
            bit_count
        )

    else:
        raise ValueError("Unknown embedding mode.")
