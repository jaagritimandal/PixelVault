
from PIL import Image

from pixelvault.encoder import encode_message
from pixelvault.decoder import decode_message


def create_test_image(path):
    image = Image.new("RGB", (100, 100), (120, 150, 200))
    image.save(path, format="PNG")


def test_sequential_roundtrip(tmp_path):
    original = tmp_path / "original.png"
    encoded = tmp_path / "encoded.png"

    create_test_image(original)

    message = "Hello PixelVault!"

    encode_message(
        str(original),
        str(encoded),
        message
    )

    assert decode_message(str(encoded)) == message


def test_kth_roundtrip(tmp_path):
    original = tmp_path / "original.png"
    encoded = tmp_path / "encoded.png"

    create_test_image(original)

    message = "Every Kth channel!"

    encode_message(
        str(original),
        str(encoded),
        message,
        mode="kth",
        k=3
    )

    assert decode_message(str(encoded), k=3) == message


def test_key_roundtrip(tmp_path):
    original = tmp_path / "original.png"
    encoded = tmp_path / "encoded.png"

    create_test_image(original)

    message = "Hidden with a key!"

    encode_message(
        str(original),
        str(encoded),
        message,
        mode="key",
        key="my-secret-key"
    )

    assert decode_message(
        str(encoded),
        key="my-secret-key"
    ) == message


def test_unicode_roundtrip(tmp_path):
    original = tmp_path / "original.png"
    encoded = tmp_path / "encoded.png"

    create_test_image(original)

    message = "Hello 🔐 नमस्ते!"

    encode_message(
        str(original),
        str(encoded),
        message
    )

    assert decode_message(str(encoded)) == message
