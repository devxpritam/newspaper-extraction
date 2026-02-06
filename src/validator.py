class DataValidator:

    @staticmethod
    def is_valid(article):
        """
        Basic validation for extracted articles.

        Newspaper OCR output can be noisy or short,
        so validation is kept minimal to avoid
        removing valid OCR results.
        """

        if not article:
            return False

        # headline must exist
        if "headline" not in article:
            return False

        # content may be short or empty in OCR cases
        if article.get("content") is None:
            article["content"] = ""

        return True
