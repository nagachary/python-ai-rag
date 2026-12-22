
from typing import List
from langchain_text_splitters import CharacterTextSplitter

class CharacterSplitter:

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.splitter = CharacterTextSplitter(separator="\n", chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    def split_text(self, text: str) -> List[str]:
        return self.splitter.split_text(text)
