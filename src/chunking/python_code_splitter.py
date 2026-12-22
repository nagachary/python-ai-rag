from pathlib import Path
from typing import List
from langchain_text_splitters import (PythonCodeTextSplitter as LangChainPythonCodeTextSplitter)

class PythonCodeSplitter:
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 100):
        self.splitter = LangChainPythonCodeTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def split_text(self, source_code: str) -> List[str]:
        """
        Split Python source code into smaller chunks.
        """
        return self.splitter.split_text(source_code)

    def split_file(self, file_path: str) -> List[str]:
        """
        Read a Python file and split its source code.
        """
        
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if path.suffix != ".py":
            raise ValueError("Only Python (.py) files are supported.")

        source_code = path.read_text(encoding="utf-8")
        return self.split_text(source_code)
        