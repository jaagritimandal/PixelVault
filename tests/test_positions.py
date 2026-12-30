
from pixelvault.position_generator import generate_positions
from pixelvault.header import HEADER_BITS


def test_sequential_positions():
    positions = generate_positions(
        500, 10, "sequential"
    )

    assert positions == list(
        range(HEADER_BITS, HEADER_BITS + 10)
    )


def test_kth_positions():
    positions = generate_positions(
        500, 5, "kth", k=3
    )

    assert positions == [
        HEADER_BITS,
        HEADER_BITS + 3,
        HEADER_BITS + 6,
        HEADER_BITS + 9,
        HEADER_BITS + 12
    ]


def test_key_positions():
    first = generate_positions(
        500, 20, "key", key="secret"
    )

    second = generate_positions(
        500, 20, "key", key="secret"
    )

    assert first == second
    assert len(set(first)) == 20


def test_different_keys():
    first = generate_positions(
        500, 20, "key", key="secret1"
    )

    second = generate_positions(
        500, 20, "key", key="secret2"
    )

    assert first != second
