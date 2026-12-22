
from typing import List
from langchain_text_splitters import NLTKTextSplitter

class NLTKSplitter:

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.splitter = NLTKTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    def split_text(self, text: str) -> List[str]:
        """
        Split text into chunks while preserving sentence boundaries.
        """
        if not text or not text.strip():
            return []

        return self.splitter.split_text(text)
