from langchain_core.messages import AIMessage
from src.agents.state import AgentState
from src.database.postgres import SessionLocal, Ticket

def ticket_node(state: AgentState) -> dict:
    db = SessionLocal()
    try:
        new_ticket = Ticket(
            user_id=state.get("user_id", "anonymous"),
            category="IT Infrastructure",
            priority="High",
            status="Open"
        )
        db.add(new_ticket)
        db.commit()
        db.refresh(new_ticket)
        ticket_id = str(new_ticket.id)
    finally:
        db.close()
        
    response_msg = f"I have officially registered an IT support ticket for you. Ticket ID: #{ticket_id}."
    return {
        "messages": [AIMessage(content=response_msg)],
        "ticket_id": ticket_id,
        "next_action": "end"
    }
