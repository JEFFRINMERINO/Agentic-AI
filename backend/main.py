from fastapi import FastAPI

from agent import run_agent
from schemas import ChatRequest, ChatResponse

# Create FastAPI application
app = FastAPI(
    title="Mini Agent AI",
    description="My First Agentic AI Project",
    version="1.0.0"
)


@app.get("/")
def home():
    """
    Home route
    """
    return {
        "message": "Mini Agent AI Backend is Running!"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Chat endpoint
    """

    reply = run_agent(request.message)

    return ChatResponse(response=reply)