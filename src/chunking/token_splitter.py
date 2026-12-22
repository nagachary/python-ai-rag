
from typing import List
from langchain_text_splitters import TokenTextSplitter

class TokenSplitter:

    def __init__(self, encoding_name: str = "cl100k_base", chunk_size: int = 500, chunk_overlap: int = 50):
        self.splitter = TokenTextSplitter(encoding_name=encoding_name, chunk_size=chunk_size, chunk_overlap=chunk_overlap )

    def split_text(self, text: str) -> List[str]:
        """
        Split text based on token count.
        """
        if not text or not text.strip():
            return []

        return self.splitter.split_text(text)
