
from pixelvault.binary_utils import (
    text_to_bytes,
    bytes_to_bits,
    bits_to_bytes,
    bytes_to_text
)


def test_text_to_bytes():
    assert text_to_bytes("A") == b"A"
    assert text_to_bytes("Hello") == b"Hello"


def test_bytes_to_bits():
    assert bytes_to_bits(b"A") == [
        0, 1, 0, 0, 0, 0, 0, 1
    ]


def test_bits_to_bytes():
    bits = [0, 1, 0, 0, 0, 0, 0, 1]
    assert bits_to_bytes(bits) == b"A"


def test_bytes_to_text():
    assert bytes_to_text(b"Hello") == "Hello"


def test_unicode_roundtrip():
    message = "Jaggu 🔐 नमस्ते"
    encoded = text_to_bytes(message)
    bits = bytes_to_bits(encoded)
    decoded_bytes = bits_to_bytes(bits)
    decoded_message = bytes_to_text(decoded_bytes)

    assert decoded_message == message


def test_empty_message():
    assert text_to_bytes("") == b""
    assert bytes_to_bits(b"") == []
    assert bits_to_bytes([]) == b""
    assert bytes_to_text(b"") == ""


def test_invalid_bit_count():
    try:
        bits_to_bytes([1, 0, 1])
        assert False, "Expected ValueError"
    except ValueError:
        pass

from pixelvault.binary_utils import (
    text_to_bytes,
    bytes_to_bits,
    bits_to_bytes,
    bytes_to_text
)


def test_text_to_bytes():
    assert text_to_bytes("A") == b"A"
    assert text_to_bytes("Hello") == b"Hello"


def test_bytes_to_bits():
    assert bytes_to_bits(b"A") == [
        0, 1, 0, 0, 0, 0, 0, 1
    ]


def test_bits_to_bytes():
    bits = [0, 1, 0, 0, 0, 0, 0, 1]
    assert bits_to_bytes(bits) == b"A"


def test_bytes_to_text():
    assert bytes_to_text(b"Hello") == "Hello"


def test_unicode_roundtrip():
    message = "Jaggu 🔐 नमस्ते"
    encoded = text_to_bytes(message)
    bits = bytes_to_bits(encoded)
    decoded_bytes = bits_to_bytes(bits)
    decoded_message = bytes_to_text(decoded_bytes)

    assert decoded_message == message


def test_empty_message():
    assert text_to_bytes("") == b""
    assert bytes_to_bits(b"") == []
    assert bits_to_bytes([]) == b""
    assert bytes_to_text(b"") == ""


def test_invalid_bit_count():
    try:
        bits_to_bytes([1, 0, 1])
        assert False, "Expected ValueError"
    except ValueError:
        pass
