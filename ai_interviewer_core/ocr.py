import pytesseract
from PIL import ImageGrab

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def capture_screen_text():
    screenshot = ImageGrab.grab()
    text = pytesseract.image_to_string(screenshot)
    return text.strip()
