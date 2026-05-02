import pytesseract
from PIL import Image

# Mac path
pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

def extract_text(path):
    img = Image.open(path)
    return pytesseract.image_to_string(img) 