class DataValidator:
    @staticmethod
    def is_valid(article):
        if not article.get("headline") or len(article.get("content", "")) < 50:
            print(f"⚠️ Validation Warning: Potential noise or short article in {article['source_file']}")
            return False
        return True