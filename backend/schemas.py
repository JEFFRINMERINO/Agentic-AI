from pydantic import BaseModel


class ChatRequest(BaseModel):
    """
    Incoming request from the frontend.
    Example:
    {
        "message": "What is 25 + 10?"
    }
    """
    message: str


class ChatResponse(BaseModel):
    """
    Outgoing response to the frontend.
    Example:
    {
        "response": "The answer is 35."
    }
    """
    response: str