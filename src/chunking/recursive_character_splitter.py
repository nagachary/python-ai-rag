
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter

class RecursiveCharacterSplitter:

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    def split_text(self, text: str) -> List[str]:
        """
        Recursively split text using natural text boundaries.
        """
        if not text or not text.strip():
            return []

        return self.splitter.split_text(text)
