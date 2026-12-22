
from langchain_core.documents import Document
from src.ingestion.document_loader import DocumentLoader, LoadedFile
from src.ingestion.document_parser import DocumentParser
from src.chunking.recursive_character_splitter import (RecursiveCharacterSplitter)
from src.chunking.markdown_header_splitter import (MarkdownSplitter)
from src.chunking.python_code_splitter import (PythonCodeSplitter)

class DocumentProcessor:

    def __init__(self):
        self.loader = DocumentLoader()
        self.parser = DocumentParser()
        self.recursive_splitter = RecursiveCharacterSplitter(chunk_size=1000, chunk_overlap=200)
        self.markdown_splitter = MarkdownSplitter()
        self.python_splitter = PythonCodeSplitter(chunk_size=1000,chunk_overlap=100)

    def process(self, file_path: str):
        # Step 1: Load document
        loaded_file = self.loader.load(file_path)
        # Step 2: Parse document
        documents = self.parser.parse(loaded_file)
        chunks = []
        # Step 3: Select splitter based on file type
        for document in documents:
            if loaded_file.file_type == ".md":
                split_documents = self.markdown_splitter.split_text(document.page_content)
                for split_document in split_documents:
                    split_document.metadata = {
                        **document.metadata,
                        **split_document.metadata
                    }

            elif loaded_file.file_type == ".py":
                split_texts = self.python_splitter.split_text(document.page_content)
                split_documents = [
                    Document(
                        page_content=text,
                        metadata=document.metadata.copy()
                    )
                    for text in split_texts
                ]

            else:
                split_texts = self.recursive_splitter.split_text(document.page_content)
                split_documents = [
                    Document(
                        page_content=text,
                        metadata=document.metadata.copy()
                    )
                    for text in split_texts
                ]
            chunks.extend(split_documents)

        # Step 4: Add chunk index
        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_index"] = index

        return chunks
