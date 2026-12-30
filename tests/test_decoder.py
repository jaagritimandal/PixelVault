
import pytest
from PIL import Image

from pixelvault.encoder import encode_message
from pixelvault.decoder import decode_message
from pixelvault.exceptions import IntegrityError


def test_wrong_key(tmp_path):
    original = tmp_path / "original.png"
    encoded = tmp_path / "encoded.png"

    Image.new("RGB", (100, 100), (100, 120, 140)).save(original)

    encode_message(
        str(original),
        str(encoded),
        "Secret message",
        mode="key",
        key="correct-key"
    )

    with pytest.raises(IntegrityError):
        decode_message(
            str(encoded),
            key="wrong-key"
        )
