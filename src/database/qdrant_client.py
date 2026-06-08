from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from src.config import settings

qdrant_client = QdrantClient(url=settings.QDRANT_HOST)
COLLECTION_NAME = "company_knowledge"

def init_qdrant():
    # Check if collection exists, if not create it
    collections = qdrant_client.get_collections().collections
    exists = any(c.name == COLLECTION_NAME for c in collections)
    
    if not exists:
        # Llama embeddings or standard small embeddings have dimensions (we simulate a simple structural chunking)
        qdrant_client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )
        
        # Seed some dummy HR data into vector space for demonstration
        # In production, you would generate real vector arrays here using HuggingFaceEmbeddings
        print(f"Collection '{COLLECTION_NAME}' created successfully.")
