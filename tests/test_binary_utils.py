
from pixelvault.binary_utils import (
    text_to_bytes,
    bytes_to_text,
    bytes_to_bits,
    bits_to_bytes
)


def test_text_conversion():
    message = "Hello PixelVault!"
    assert bytes_to_text(text_to_bytes(message)) == message


def test_bit_conversion():
    original = b"A"
    bits = bytes_to_bits(original)

    assert bits == [0, 1, 0, 0, 0, 0, 0, 1]
    assert bits_to_bytes(bits) == original


def test_unicode():
    message = "Jaggu 🔐 नमस्ते"
    assert bytes_to_text(
        bits_to_bytes(
            bytes_to_bits(text_to_bytes(message))
        )
    ) == message


def test_empty_data():
    assert bytes_to_bits(b"") == []
    assert bits_to_bytes([]) == b""


def test_invalid_bit_count():
    try:
        bits_to_bytes([1, 0, 1])
        assert False
    except ValueError:
        pass
