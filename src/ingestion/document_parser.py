from io import BytesIO
from pypdf import PdfReader
from langchain_core.documents import Document
from src.ingestion.document_loader import LoadedFile

class DocumentParser:

    def parse(self, loaded_file: LoadedFile):

        if loaded_file.file_type == ".pdf":
            return self._parse_pdf(loaded_file)

        elif loaded_file.file_type in [".txt", ".md", ".py"]:
            return self._parse_text(loaded_file)

        else:
            raise ValueError(
                f"Unsupported file type: {loaded_file.file_type}"
            )

    def _parse_text(self, loaded_file: LoadedFile):

        text = loaded_file.content.decode("utf-8")

        if not text.strip():
            return []

        document = Document(
            page_content=text,
            metadata={
                "file_name": loaded_file.file_name,
                "file_path": loaded_file.file_path,
                "file_type": loaded_file.file_type
            }
        )

        return [document]

    def _parse_pdf(self, loaded_file: LoadedFile):

        reader = PdfReader(BytesIO(loaded_file.content))

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if not text or not text.strip():
                continue

            document = Document(
                page_content=text,
                metadata={
                    "file_name": loaded_file.file_name,
                    "file_path": loaded_file.file_path,
                    "file_type": loaded_file.file_type,
                    "page_number": page_number
                }
            )

            documents.append(document)

        return documents
