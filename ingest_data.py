from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from langchain_huggingface import HuggingFaceEmbeddings
from src.config import settings

def seed_knowledge_base():
    client = QdrantClient(url=settings.QDRANT_HOST)
    collection_name = "company_knowledge"
    
    # Initialize the model locally
    print("Loading embedding model locally...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    documents = [
        {"id": 1, "text": "HR Leave Policy: Employees are entitled to 25 annual leave days. Apply via the HR portal 2 weeks in advance."},
        {"id": 2, "text": "Reimbursement Policy: Gym, health allowances, and technical learning courses are reimbursable up to 15,000 INR per year."},
        {"id": 3, "text": "Office Wifi Details: Employees can connect to the 'TechAhead_Corp' network using their LDAP credentials."}
    ]
    
    points = []
    print("Generating local embeddings and uploading to Qdrant...")
    for doc in documents:
        # Generate vector array locally using the library
        vector = embeddings.embed_query(doc["text"])
        points.append(
            PointStruct(
                id=doc["id"],
                vector=vector,
                payload={"text": doc["text"]}
            )
        )
        
    client.upsert(collection_name=collection_name, points=points)
    print("Successfully indexed enterprise data into Qdrant vector space locally!")

if __name__ == "__main__":
    seed_knowledge_base()