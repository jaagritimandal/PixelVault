
def text_to_bytes(message: str) -> bytes:
    return message.encode("utf-8")


def bytes_to_text(data: bytes) -> str:
    return data.decode("utf-8")


def bytes_to_bits(data: bytes) -> list[int]:
    bits = []

    for byte in data:
        for position in range(7, -1, -1):
            bits.append((byte >> position) & 1)

    return bits


def bits_to_bytes(bits: list[int]) -> bytes:
    if len(bits) % 8 != 0:
        raise ValueError("Bit count must be divisible by 8.")

    result = bytearray()

    for i in range(0, len(bits), 8):
        byte = 0

        for bit in bits[i:i + 8]:
            if bit not in (0, 1):
                raise ValueError("Invalid bit.")

            byte = (byte << 1) | bit

        result.append(byte)

    return bytes(result)
