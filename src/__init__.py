# src/__init__.py

# This file makes 'src' a package.
# We import the main classes here so they can be accessed directly from 'src'.

from .extractor import NewspaperExtractor
from .processor import ArticleSegmenter
from .cleaner import DataCleaner
from .validator import DataValidator