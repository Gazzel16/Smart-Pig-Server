from pydantic import BaseModel

class ChatRequest(BaseModel):
    request: str

class ChatResponse(BaseModel):
    response: str
