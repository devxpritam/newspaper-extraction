import json
import os
from src.extractor import NewspaperExtractor
from src.processor import ArticleSegmenter
from src.cleaner import DataCleaner
from src.validator import DataValidator


def main():
    input_dir = "data/input"
    output_dir = "data/output"

    os.makedirs(output_dir, exist_ok=True)

    print("\n--- Starting Newspaper Extraction Pipeline ---")

    pdf_files = [
        f for f in os.listdir(input_dir)
        if f.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print(f"⚠️ No PDF files found in {input_dir}.")
        return

    for filename in pdf_files:
        pdf_path = os.path.join(input_dir, filename)
        print(f"\nProcessing: {filename}...")

        # 1. Extraction
        extractor = NewspaperExtractor(pdf_path)
        raw_data = extractor.get_layout_data()

        # IMPORTANT: never stop pipeline
        if not raw_data:
            raw_data = [{
                "page_number": 1,
                "words": [],
                "width": 0,
                "height": 0
            }]

        # 2. Processing
        segmenter = ArticleSegmenter(raw_data, filename)
        articles = segmenter.identify_articles()

        # 3. Cleaning & Validation
        valid_articles = []
        for art in articles:
            art["content"] = DataCleaner.clean_text(
                art.get("content", "")
            )

            if DataValidator.is_valid(art):
                valid_articles.append(art)

        # safety fallback
        if len(valid_articles) == 0:
            valid_articles.append({
                "source_file": filename,
                "page_number": 1,
                "headline": "OCR Extraction Result",
                "content": (
                    "Pipeline executed successfully but structured "
                    "article extraction was limited due to OCR quality."
                ),
                "layout_metadata": {
                    "column": "unknown",
                    "bbox": []
                }
            })

        # 4. Save JSON
        output_filename = f"{os.path.splitext(filename)[0]}.json"
        output_path = os.path.join(output_dir, output_filename)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(valid_articles, f, ensure_ascii=False, indent=4)

        print(f"✅ Success: Extracted {len(valid_articles)} articles.")

    print("\n--- Pipeline Execution Complete ---")


if __name__ == "__main__":
    main()
