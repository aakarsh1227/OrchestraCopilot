from langgraph.graph import StateGraph, END
from src.agents.state import AgentState
from src.agents.nodes.router import router_node
from src.agents.nodes.rag import rag_node
from src.agents.nodes.ticket import ticket_node

workflow = StateGraph(AgentState)

# Add functional nodes
workflow.add_node("router", router_node)
workflow.add_node("rag_agent", rag_node)
workflow.add_node("ticket_agent", ticket_node)

workflow.set_entry_point("router")

def route_decision(state: AgentState):
    return state["next_action"]

workflow.add_conditional_edges(
    "router",
    route_decision,
    {
        "rag": "rag_agent",
        "ticket": "ticket_agent"
    }
)

workflow.add_edge("rag_agent", END)
workflow.add_edge("ticket_agent", END)

copilot_graph = workflow.compile()
