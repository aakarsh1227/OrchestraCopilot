from langchain_huggingface import HuggingFaceEndpoint
from src.agents.state import AgentState
from src.config import settings

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    huggingfacehub_api_token=settings.HUGGINGFACEHUB_API_TOKEN,
    temperature=0.1
)

def router_node(state: AgentState) -> dict:
    last_message = state["messages"][-1].content.lower()
    
    # We construct strict conditional checks or low-latency LLM calls
    if "ticket" in last_message or "broken" in last_message or "not working" in last_message:
        return {"next_action": "ticket"}
    else:
        return {"next_action": "rag"}
