import sys
import io
from PIL import Image


def read_image_bytes_from_stdin() -> bytes:
    msg_error='No input bytes on stdin. Pass an image via pipe or "< file.png".'
    if sys.stdin.isatty():
        raise ValueError(msg_error)
    data = sys.stdin.buffer.read()
    if not data:
        raise ValueError(msg_error)

    return data


def image_from_bytes(data: bytes) -> Image.Image:
    try:
        img = Image.open(io.BytesIO(data))
        return img.convert('RGB')
    except Exception as e:
        raise ValueError(f'Failed to decode image bytes: {e}') from e

