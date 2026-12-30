
# PixelVault

PixelVault is a Python-based image steganography tool
that hides text messages inside PNG images using
Least Significant Bit (LSB) encoding.

## Features

- Sequential LSB encoding
- Every K-th channel encoding
- Key-based pseudorandom encoding
- UTF-8 message support
- CRC32 integrity verification
- Command-line interface

## Installation

```bash
pip install -r requirements.txt
```

## Encoding

Sequential:

```bash
python main.py encode samples/test.png output/secret.png "Hello World"
```

Every K-th channel:

```bash
python main.py encode samples/test.png output/secret.png "Hello World" --mode kth --k 3
```

Key-based:

```bash
python main.py encode samples/test.png output/secret.png "Hello World" --mode key --key mysecret
```

## Decoding

Sequential:

```bash
python main.py decode output/secret.png
```

Every K-th channel:

```bash
python main.py decode output/secret.png --k 3
```

Key-based:

```bash
python main.py decode output/secret.png --key mysecret
```

## Technologies

- Python
- Pillow
- Pytest
- Bitwise operations
- SHA-256
- CRC32

## Note

Key-based positioning is not encryption. It makes the
embedding positions harder to predict, but does not
cryptographically protect the message.
