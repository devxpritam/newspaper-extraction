import re

class DataCleaner:
    @staticmethod
    def clean_text(text):
        if not text: return ""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Fix hyphenated words at line breaks
        text = re.sub(r'(\w+)-\s+(\w+)', r'\1\2', text)
        return text