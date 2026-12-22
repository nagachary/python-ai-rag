import os
from typing import List
from dotenv import load_dotenv
from google import genai
from google.genai import types
from langchain_core.embeddings import Embeddings

load_dotenv()

class EmbeddingService(Embeddings):

    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        self.model = os.getenv("EMBEDDING_MODEL")
        self.dimensions = int(
            os.getenv("EMBEDDING_DIMENSION", "768")
        )
        if not api_key:
            raise ValueError("GOOGLE_API_KEY is missing in .env")
        if not self.model:
            raise ValueError("EMBEDDING_MODEL is missing in .env")
        self.client = genai.Client(api_key=api_key)


    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        if any(not text.strip() for text in texts):
            raise ValueError("Document text cannot be empty")
        response = self.client.models.embed_content(
            model=self.model,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=self.dimensions
            )
        )
        return [
            embedding.values
            for embedding in response.embeddings
        ]

    def embed_query(self, text: str) -> List[float]:
        if not text or not text.strip():
            raise ValueError("Query text cannot be empty")
        response = self.client.models.embed_content(
            model=self.model,
            contents=text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=self.dimensions
            )
        )
        return response.embeddings[0].values
