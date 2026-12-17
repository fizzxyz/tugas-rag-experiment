import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "data" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

QDRANT_PATH = BASE_DIR / "qdrant_data"

COLLECTION_NAME = "rag_documents"

EMBEDDING_MODEL = (
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b",
)

# Opsional: kosongkan untuk memakai endpoint resmi Groq.
# Berguna bila Groq diakses melalui proxy lokal.
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL") or None

# Parameter RAG yang dieksperimenkan pada tugas ini.
# Nilai default sama seperti repository asal; dapat diubah lewat
# environment variable tanpa mengubah kode, misalnya TOP_K=8.
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.0"))

TOP_K = int(os.getenv("TOP_K", "8"))
BRIEF_TOP_K = 6

# Token-aware chunking.
# The embedding model has a max sequence length of 128 tokens.
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "100"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "20"))
