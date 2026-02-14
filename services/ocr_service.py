from PIL import Image
import pytesseract

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_image(image: Image.Image) -> str:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
    return pytesseract.image_to_string(image)
