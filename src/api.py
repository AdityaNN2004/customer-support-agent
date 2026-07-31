# src/api.py
import uuid
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from src.graph.workflow import graph
from src.utils.logger import logger

app = FastAPI(title="Customer Support Agent API")

# Serve static frontend files (if you place them in ./static)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    thread_id: str | None = None  # optional; if not provided, generate a new one

class ChatResponse(BaseModel):
    reply: str
    thread_id: str
    debug: dict | None = None      # optional: route, refund_status, etc.

@app.get("/")
async def root():
    """Serve the chat interface."""
    return FileResponse("static/index.html")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process a user message and return the agent's reply."""
    # 1. Use provided thread_id or generate a new one
    thread_id = request.thread_id or str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    # 2. Build the initial state (only the message is needed; graph will fill the rest)
    initial_state = {
        "messages": [HumanMessage(content=request.message)],
        "next_agent": "",
        "order_id": None,
        "extracted_entities": {},
        "refund_status": ""
    }

    try:
        # 3. Invoke the graph
        final_state = graph.invoke(initial_state, config=config)
    except Exception as e:
        logger.error(f"Graph execution error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

    # 4. Extract the final reply
    reply = final_state["messages"][-1].content

    # 5. (Optional) Gather debug info
    debug_info = {
        "next_agent": final_state.get("next_agent"),
        "order_id": final_state.get("order_id"),
        "refund_status": final_state.get("refund_status"),
        "extracted_entities": final_state.get("extracted_entities")
    }

    return ChatResponse(
        reply=reply,
        thread_id=thread_id,
        debug=debug_info
    )