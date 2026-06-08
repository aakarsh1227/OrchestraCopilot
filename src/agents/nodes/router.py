from langchain_huggingface import HuggingFaceEndpoint
from src.agents.state import AgentState
from src.config import settings

llm = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.3",
    huggingfacehub_api_token=settings.HUGGINGFACEHUB_API_TOKEN,
    temperature=0.1,
    max_new_tokens=10
)

def router_node(state: AgentState) -> dict:
    last_user_message = state["messages"][-1].content
    response = "rag"  # safe default initializing

    prompt = f"""<s>[INST] You are an automated enterprise routing engine system.
Analyze the user message and output exactly one word based on its core classification intent.

CLASSIFICATION RULES:
- If the text is an informational query asking about company regulations, vacation allocations, wifi setup details, or reimbursements, write exactly: rag
- If the text is reporting an active system error, damage, software bug, physical hardware failure, or broken machinery, write exactly: ticket

User message to evaluate: "{last_user_message}"

Output only the single classification word (rag or ticket) with no trailing text or spaces: [/INST]"""

    try:
        raw_response = llm.invoke(prompt)
        response = raw_response.strip().lower()
        print(f"--- [ROUTER NODE EVALUATION] Model output parsed string: '{response}' ---")
    except Exception as e:
        print(f"--- [ROUTER ERROR] Fallback logic engaged due to: {str(e)} ---")
        msg_lower = last_user_message.lower()
        
        hardware_keywords = [
            "broken", "crack", "won't turn on", "not working", "ticket", 
            "failure", "black", "boot", "laptop", "screen", "monitor", "crash"
        ]
        
        if any(w in msg_lower for w in hardware_keywords):
            response = "ticket"
        else:
            response = "rag"

    # Force a clean update to your graph's AgentState
    return {"next_action": response}