from schema.chat_bot_schemat import ChatRequest, ChatResponse
from service.chat_bot_service import get_chatbot_response
from fastapi import HTTPException

def chat_bot_controller(request: ChatRequest) -> ChatResponse:
    try:
        reply_text = get_chatbot_response(request.request)
        return ChatResponse(response=reply_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ChatBot error: {str(e)}")