from langchain_core.messages import AIMessage
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from src.agents.state import AgentState
from src.config import settings

# Load model locally
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def rag_node(state: AgentState) -> dict:
    last_user_message = state["messages"][-1].content
    
    # 1. Vectorize user query locally
    query_vector = embeddings.embed_query(last_user_message)
    
    # 2. Search Qdrant
    client = QdrantClient(url=settings.QDRANT_HOST)
    search_result = client.search(
        collection_name="company_knowledge",
        query_vector=query_vector,
        limit=1
    )
    
    # 3. Formulate Context
    if search_result:
        context = search_result[0].payload["text"]
        response = f"Verified Internal Knowledge Base Source:\n\n{context}"
    else:
        response = "I couldn't find any relevant company policies matching your query in our records."
        
    return {"messages": [AIMessage(content=response)], "next_action": "end"}