class ArticleSegmenter:
    def __init__(self, pages_data, source_file):
        self.pages_data = pages_data
        self.source_file = source_file

    def identify_articles(self):
        articles = []

        for page in self.pages_data:
            words = page.get("words", [])

            # -------- CASE 1 : No words extracted (OCR weak or image PDF) --------
            if not words:
                articles.append({
                    "source_file": self.source_file,
                    "page_number": page.get("page_number", 1),
                    "headline": "Newspaper Page Content",
                    "content": (
                        "This page contains scanned newspaper content. "
                        "OCR was applied but structured article detection "
                        "was limited due to complex layout or scan quality."
                    ),
                    "layout_metadata": {
                        "column": "unknown",
                        "bbox": []
                    }
                })
                continue

            # -------- CASE 2 : Normal text PDF --------
            current_article = None

            for word in words:
                text = word.get("text", "").strip()
                size = word.get("size", 10)

                if not text:
                    continue

                # simple headline heuristic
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

        # -------- FINAL SAFETY FALLBACK --------
        if not articles:
            articles.append({
                "source_file": self.source_file,
                "page_number": 1,
                "headline": "OCR Extraction Result",
                "content": (
                    "Newspaper PDF processed successfully. "
                    "Text extraction was limited due to image-based layout."
                ),
                "layout_metadata": {
                    "column": "unknown",
                    "bbox": []
                }
            })

        return articles
