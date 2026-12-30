
import argparse
import sys
from pathlib import Path

# Make the src package importable when running main.py directly.
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent / "src")
)

from pixelvault.encoder import encode_message
from pixelvault.decoder import decode_message
from pixelvault.exceptions import PixelVaultError


def main():
    parser = argparse.ArgumentParser(
        description="PixelVault - Image Steganography"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ENCODE
    encode_parser = subparsers.add_parser("encode")

    encode_parser.add_argument("input")
    encode_parser.add_argument("output")
    encode_parser.add_argument("message")

    encode_parser.add_argument(
        "--mode",
        choices=["sequential", "kth", "key"],
        default="sequential"
    )

    encode_parser.add_argument("--k", type=int)
    encode_parser.add_argument("--key")

    # DECODE
    decode_parser = subparsers.add_parser("decode")

    decode_parser.add_argument("input")
    decode_parser.add_argument("--k", type=int)
    decode_parser.add_argument("--key")

    args = parser.parse_args()

    try:
        if args.command == "encode":

            encode_message(
                args.input,
                args.output,
                args.message,
                args.mode,
                args.k,
                args.key
            )

            print("Message successfully encoded!")
            print("Output:", args.output)

        elif args.command == "decode":

            message = decode_message(
                args.input,
                args.k,
                args.key
            )

            print("\nHidden message:")
            print(message)

    except (PixelVaultError, ValueError, OSError) as error:
        print("Error:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
