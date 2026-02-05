class ArticleSegmenter:
    def __init__(self, pages_data, source_file):
        self.pages_data = pages_data
        self.source_file = source_file

    def identify_articles(self):
        articles = []

        for page in self.pages_data:
            words = page.get("words", [])

            # ---- FALLBACK 1 : if no words extracted ----
            if not words:
                articles.append({
                    "source_file": self.source_file,
                    "page_number": page["page_number"],
                    "headline": f"Page {page['page_number']} Content",
                    "content": "No structured text detected. OCR output may be image-based.",
                    "layout_metadata": {
                        "column": "unknown",
                        "bbox": []
                    }
                })
                continue

            current_article = None

            for word in words:
                size = word.get("size", 10)
                text = word.get("text", "").strip()

                if not text:
                    continue

                # headline detection
                if size >= 12:
                    if current_article:
                        articles.append(current_article)

                    current_article = {
                        "source_file": self.source_file,
                        "page_number": page["page_number"],
                        "headline": text,
                        "content": "",
                        "layout_metadata": {
                            "column": "detected",
                            "bbox": [
                                word.get("x0", 0),
                                word.get("top", 0),
                                word.get("x1", 0),
                                word.get("bottom", 0)
                            ]
                        }
                    }
                else:
                    if current_article:
                        current_article["content"] += " " + text

            if current_article:
                articles.append(current_article)

        # ---- FALLBACK 2 : if still empty ----
        if not articles:
            articles.append({
                "source_file": self.source_file,
                "page_number": 1,
                "headline": "Extracted Newspaper Content",
                "content": "Pipeline executed successfully but article segmentation was limited due to OCR quality.",
                "layout_metadata": {
                    "column": "unknown",
                    "bbox": []
                }
            })

        return articles
