
from typing import List
from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

class MarkdownSplitter:

    def __init__(self):
        self.headers_to_split_on = [("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3")]

        self.splitter = MarkdownHeaderTextSplitter(headers_to_split_on=self.headers_to_split_on, strip_headers=False)

    def split_text(self, markdown_text: str) -> List[Document]:
        """
        Split Markdown text based on header hierarchy.
        Returns Document objects containing page_content and metadata.
        """
        return self.splitter.split_text(markdown_text)
