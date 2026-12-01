import os
import json
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL = os.getenv("EMBED_MODEL")
KB_FOLDER = os.getenv("KB_FOLDER")
VECTOR_STORE_FILE = os.getenv("VECTOR_STORE_FILE")


# Get embedding of text
def get_embedding(text):
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )
    return response.data[0].embedding


# Cosine similarity
def cosine_similarity(A, B):
    dot_prod = np.dot(A, B)
    norm_a = np.linalg.norm(A)
    norm_b = np.linalg.norm(B)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_prod / (norm_a * norm_b)


# Load all txt documents
def load_documents(folder=KB_FOLDER):
    if not folder or not os.path.exists(folder):
        raise FileNotFoundError(
            f"Knowledge base folder not found: {folder}"
        )

    documents = []

    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue

        path = os.path.join(folder, filename)

        with open(path, "r", encoding="utf-8") as f:
            documents.append({
                "source": filename,
                "text": f.read()
            })

    return documents


# Add embeddings to chunks
def add_embeddings(chunks):
    for chunk in chunks:
        chunk["vector"] = get_embedding(chunk["text"])

    return chunks


# Split one document into chunks
def chunk_document(document):
    chunks = []
    chunk_id = 0

    for part in document["text"].split("\n\n"):
        part = part.strip()

        if part:
            chunks.append({
                "source": document["source"],
                "chunk_id": chunk_id,
                "text": part
            })

            chunk_id += 1

    return chunks


# Create chunks from all documents
def create_chunks():
    documents = load_documents()

    chunks = []

    for document in documents:
        chunks.extend(
            chunk_document(document)
        )

    return chunks


def save_vector_store(chunks):
    with open(VECTOR_STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=4)


def load_vector_store():
    with open(VECTOR_STORE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# ------------------------------
# Main
# ------------------------------
def load_chunks():
    chunks = []

    if os.path.exists(VECTOR_STORE_FILE):
        try:
            chunks = load_vector_store()
        except json.JSONDecodeError:
            chunks = []

    if chunks:
        print(f"Loaded {len(chunks)} chunks from the vector store file {VECTOR_STORE_FILE}")
    else:
        chunks = create_chunks()
        chunks = add_embeddings(chunks)
        save_vector_store(chunks)
        print(f"Created and embedded {len(chunks)} chunks and saved to the vector store file")

    return chunks


chunks = load_chunks()


def search(query, top_k=3):
    query_vector = get_embedding(query)

    results = []

    for chunk in chunks:
        score = cosine_similarity(
            query_vector,
            chunk["vector"]
        )

        results.append({
            "score": float(score),
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
            "size": len(chunk["text"])
        })

    results.sort(
        key=lambda rec: rec["score"],
        reverse=True
    )

    return results[:top_k]