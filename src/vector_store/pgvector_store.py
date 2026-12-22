import os
import psycopg
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb
from psycopg.errors import UniqueViolation
from dotenv import load_dotenv
from pgvector.psycopg import register_vector
from pgvector import Vector

load_dotenv()

class PgVectorStore:

    def __init__(self):
        self.db_config = {
            "host": os.getenv("DB_HOST", "localhost"),
            "port": int(os.getenv("DB_PORT", "5432")),
            "dbname": os.getenv("DB_NAME"),
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD")
        }
        required_values = ["dbname", "user", "password"]
        for key in required_values:
            if not self.db_config[key]:
                raise ValueError(f"Database configuration missing: {key}")

    def store_document(
        self,
        file_name,
        file_path,
        file_type,
        file_hash,
        chunks,
        embeddings
    ):
        if len(chunks) != len(embeddings):
            raise ValueError("Number of chunks must match number of embeddings")
        if not chunks:
            raise ValueError("No document chunks provided")
        try:
            with psycopg.connect(
                **self.db_config,
                row_factory=dict_row
            ) as connection:
                register_vector(connection)
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO documents (
                            file_name,
                            file_path,
                            file_type,
                            file_hash
                        )
                        VALUES (%s, %s, %s, %s)
                        RETURNING id
                        """,
                        (
                            file_name,
                            file_path,
                            file_type,
                            file_hash
                        )
                    )
                    document_id = cursor.fetchone()["id"]
                    for index, (chunk, embedding) in enumerate(
                        zip(chunks, embeddings)
                    ):
                        cursor.execute(
                            """
                            INSERT INTO document_chunks (
                                document_id,
                                chunk_index,
                                content,
                                embedding,
                                metadata
                            )
                            VALUES (%s, %s, %s, %s, %s)
                            """,
                            (
                                document_id,
                                index,
                                chunk.page_content,
                                embedding,
                                Jsonb(chunk.metadata or {})
                            )
                        )
            return document_id

        except UniqueViolation as error:
            if error.diag.constraint_name == "documents_file_hash_key":
                raise ValueError(
                    f"Document '{file_name}' already exists. "
                    "A document with the same content has already "
                    "been uploaded."
                ) from error
            raise

    def similarity_search(self, query_embedding, top_k=5):
        if top_k <= 0:
            raise ValueError("top_k must be greater than zero")
        with psycopg.connect(
            **self.db_config,
            row_factory=dict_row
        ) as connection:
            register_vector(connection)
            with connection.cursor() as cursor:
                query_vector = Vector(query_embedding)
                cursor.execute(
                    """
                    SELECT
                        id,
                        document_id,
                        chunk_index,
                        content,
                        metadata,
                        embedding <=> %s AS distance
                    FROM document_chunks
                    ORDER BY embedding <=> %s
                    LIMIT %s
                    """,
                    (
                        query_vector,
                        query_vector,
                        top_k
                    )
                )
                results = cursor.fetchall()
        return results
