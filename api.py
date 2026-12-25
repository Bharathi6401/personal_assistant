from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from memory_extractor import extract_memory_action
from conversation_manager import (
    add_message,
    get_conversation_history
)
from memory_manager import (
    get_user_memory,
    add_interest,
    remove_interest,
    update_user_memory
)
from llm_service import generate_response

app = FastAPI(
    title="AI Personal Assistant",
    description="An AI assistant with persistent memory and tool calling",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    user_id: str
    conversation_id: str
    message: str



@app.post("/chat")
def chat(request: ChatRequest):

    # Validate message
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    # Retrieve conversation history
    history = get_conversation_history(
        request.user_id,
        request.conversation_id
    )

    # Retrieve persistent user memory
    user_memory = get_user_memory(request.user_id)

    # Generate AI response
    response = generate_response(
        history,
        request.message,
        user_memory
    )

    # Save user message
    add_message(
        request.user_id,
        request.conversation_id,
        "user",
        request.message
    )

    # Save assistant response
    add_message(
        request.user_id,
        request.conversation_id,
        "assistant",
        response
    )

    return {
        "user_id": request.user_id,
        "conversation_id": request.conversation_id,
        "response": response
    }

