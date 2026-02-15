import asyncio

from funcs.ocr import ocr_image, configure_tesseract
from funcs.image import read_image_bytes_from_stdin, image_from_bytes
from funcs.translator import llm_translate
from core.llm import init_llm
from config.config import settings


async def process_stdin_image(
    ocr_lang: str,
    src_lang: str,
    dst_lang: str,
) -> str:
    raw = read_image_bytes_from_stdin()
    img = image_from_bytes(raw)
    text = ocr_image(img, lang=ocr_lang)
    return await llm_translate(text, source=src_lang, target=dst_lang)


async def main():
    try:
        await init_llm()
        configure_tesseract(settings.tesseract_cmd)
        out = await process_stdin_image(
            ocr_lang=settings.ocr_lang,
            src_lang=settings.from_lang,
            dst_lang=settings.to_lang,
        )
        print(out)
    except Exception as e:
        print(f'Error: {e}')


if __name__ == '__main__':
    raise SystemExit(asyncio.run(main()))

