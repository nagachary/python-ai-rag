from pathlib import Path

class LoadedFile:
    def __init__(self, file_name: str, file_path: str, file_type: str, content: bytes):
        self.file_name = file_name
        self.file_path = file_path
        self.file_type = file_type
        self.content = content

class DocumentLoader:

    SUPPORTED_EXTENSIONS = {".txt", ".md", ".py", ".pdf"}

    def load(self, file_path: str) -> LoadedFile:

        path = Path(file_path)

        # Validate file existence
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if not path.is_file():
            raise ValueError(f"Not a file: {file_path}")

        # Validate file extension
        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {extension}")

        # Read file using with open()
        with open(path, "rb") as file:
            content = file.read()

        return LoadedFile(
            file_name=path.name,
            file_path=str(path.resolve()),
            file_type=extension,
            content=content
        )