import pytesseract
from PIL import Image
import fitz  # PyMuPDF
import io

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    # For images
    image = Image.open(uploaded_file)
    text = pytesseract.image_to_string(image)
    return text
