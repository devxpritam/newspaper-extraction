import pdfplumber
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os


class NewspaperExtractor:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def get_layout_data(self):
        pages_data = []

        try:
            with pdfplumber.open(self.pdf_path) as pdf:

                for i, page in enumerate(pdf.pages):
                    print(f"Processing page {i+1}")

                    # Try normal text extraction first
                    words = page.extract_words(
                        extra_attrs=["fontname", "size"]
                    )

                    # ---- OCR fallback ----
                    if not words or len(words) == 0:
                        print(f"⚠ No text found, using OCR on page {i+1}")

                        images = convert_from_path(
                            self.pdf_path,
                            dpi=300,
                            first_page=i+1,
                            last_page=i+1
                        )

                        img = images[0]

                        # Convert to grayscale (important)
                        img = img.convert("L")

                        ocr_text = pytesseract.image_to_string(
                            img,
                            lang="eng",
                            config="--psm 6"
                        )

                        # Convert OCR text into word-like structure
                        words = []
                        y = 50
                        for line in ocr_text.split("\n"):
                            if line.strip():
                                words.append({
                                    "text": line.strip(),
                                    "size": 12,
                                    "x0": 0,
                                    "x1": 100,
                                    "top": y,
                                    "bottom": y + 10
                                })
                                y += 15

                    pages_data.append({
                        "page_number": i + 1,
                        "words": words,
                        "width": page.width,
                        "height": page.height
                    })

            return pages_data

        except Exception as e:
            print(f"❌ Error processing {self.pdf_path}: {e}")
            return []
