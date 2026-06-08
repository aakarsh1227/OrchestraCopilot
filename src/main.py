from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from src.database.postgres import init_db
from src.database.qdrant_client import init_qdrant
from src.agents.graph import copilot_graph
from fastapi.responses import HTMLResponse
import os
from src.services.websocket_manager import manager

app = FastAPI(title="Enterprise AI Knowledge Assistant")

@app.on_event("startup")
def on_startup():
    init_db()
    init_qdrant()

class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.get("/", response_class=HTMLResponse)
async def get_portal():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "index.html")
    
    # Read the HTML file content
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    return HTMLResponse(content=html_content)
@app.post("/api/chat")
async def chat_endpoint(payload: ChatRequest):
    # Initialize inputs into state management graph
    inputs = {
        "messages": [HumanMessage(content=payload.message)],
        "user_id": payload.user_id
    }
    
    # Run the processing workflow graph 
    output = await copilot_graph.ainvoke(inputs)
    final_reply = output["messages"][-1].content
    
    # If a ticket was automatically generated, stream an async notification via WebSockets
    if "ticket_id" in output and output["ticket_id"]:
        await manager.send_personal_message(
            {
                "event": "TICKET_CREATED",
                "ticket_id": output["ticket_id"],
                "status": "In Progress"
            }, 
            user_id=payload.user_id
        )
        
    return {"response": final_reply}

@app.websocket("/ws/tickets/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    await manager.connect(user_id, websocket)
    try:
        while True:
            # Keep connection alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(user_id, websocket)
