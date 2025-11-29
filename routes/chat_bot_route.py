from fastapi import APIRouter
from schema.chat_bot_schemat import ChatRequest, ChatResponse
from controller.chat_bot_controller import chat_bot_controller

router = APIRouter()

@router.post(
    "/",
    response_model=ChatResponse,
    summary="Send a message to the chatbot",
    description="Sends a user message to the chatbot powered by Google Gemini AI and returns the chatbot's response.",
    tags=["Chatbot"]
)
def chat_endpoint(request: ChatRequest):
    """
    This endpoint accepts a user message and returns the chatbot response.
    """
    return chat_bot_controller(request)
