import os
from dotenv import load_dotenv

load_dotenv()

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL","sentence-transformers/all-MiniLM-L6-v2")

VECTOR_DB_HOST=os.getenv("VECTOR_DB_HOST","localhost")
VECTOR_DB_PORT=int(os.getenv("VECTOR_DB_PORT","6333"))
VECTOR_DB_TIMEOUT=int(os.getenv("VECTOR_DB_TIMEOUT","30"))