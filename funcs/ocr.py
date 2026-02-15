import shutil
import pytesseract

def configure_tesseract(binary: str | None = None) -> str:
    candidates = [binary] if binary else []
    candidates += ['tesseract', 'tesseract-ocr']

    for c in candidates:
        if not c:
            continue
        path = shutil.which(c) or (c if c.startswith('/') else None)
        if path:
            pytesseract.pytesseract.tesseract_cmd = path
            return path

    raise RuntimeError('Tesseract OCR not found. Install "tesseract-ocr" and language packs.')


def ocr_image(img, lang: str = 'eng') -> str:
    text = pytesseract.image_to_string(img, lang=lang)
    return text.strip()
