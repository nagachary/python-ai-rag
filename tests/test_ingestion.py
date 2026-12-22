import hashlib
from src.ingestion.document_processor import DocumentProcessor
from src.embeddings.embedding_service import EmbeddingService
from src.vector_store import PgVectorStore

FILE_PATH = "docs/spring_boot_guide.txt"

def main():

    print("\n========== FILE HASH ==========")
    with open(FILE_PATH, "rb") as file:
        file_content = file.read()
    file_hash = hashlib.sha256(file_content).hexdigest()
    print("SHA-256:", file_hash)

    print("\n========== DOCUMENT PROCESSING ==========")
    processor = DocumentProcessor()
    chunks = processor.process(FILE_PATH)
    print("Total chunks:", len(chunks))
    if not chunks:
        raise ValueError("No chunks generated!")
    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index}:")
        print(chunk.page_content)

    print("\n========== EMBEDDING GENERATION ==========")
    embedding_service = EmbeddingService()
    texts = [chunk.page_content for chunk in chunks]
    embeddings = embedding_service.embed_documents(texts)
    print("Total embeddings:", len(embeddings))
    print("Embedding dimension:", len(embeddings[0]))

    print("\n========== POSTGRESQL STORAGE ==========")

    vector_store = PgVectorStore()
    try:
        document_id = vector_store.store_document(
            file_name="spring_boot_guide.txt",
            file_path=FILE_PATH,
            file_type=".txt",
            file_hash=file_hash,
            chunks=chunks,
            embeddings=embeddings
        )
        print("Document stored successfully!")
        print("Document ID:", document_id)

    except ValueError as error:
        print("Ingestion skipped:", error)

    print("\n========== VECTOR SIMILARITY SEARCH ==========")

    query = "How does Spring Boot support dependency injection?"
    query_embedding = embedding_service.embed_query(query)
    results = vector_store.similarity_search(
        query_embedding=query_embedding,
        top_k=3
    )
    print("User query:", query)
    print("\nRetrieved results:")
    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Content:", result["content"])
        print("Metadata:", result["metadata"])
        print("Cosine distance:", result["distance"])
    print("\n========== TEST COMPLETED ==========")

if __name__ == "__main__":
    main()
