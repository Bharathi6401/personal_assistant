from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from memory_extractor import extract_memory_action
from conversation_manager import (
    add_message,
    get_conversation_history,
    get_conversation_summary,
    summarize_old_messages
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

class MemoryUpdateRequest(BaseModel):
    user_id: str
    action: str
    value: str
    confirmed: bool = False

@app.post(
    "/chat",
    responses={
        200: {
            "description": "Chat response generated successfully."
        },
        400: {
            "description": "Message cannot be empty."
        },
        404: {
            "description": "User not found."
        },
        422: {
            "description": "Request validation error."
        }
    }
)
def chat(request: ChatRequest):

    # Validate message
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )
    user_memory = get_user_memory(request.user_id)

    if not user_memory:
        raise HTTPException(
            status_code=404,
            detail=f"User '{request.user_id}' not found."
        )
    # Detect memory-related action
    memory_action = extract_memory_action(request.message)

    print("Detected memory action:", memory_action)
    if memory_action.action == "add_interest":
        add_interest(
            request.user_id,
            memory_action.value
        )

    elif memory_action.action == "remove_interest":
        remove_interest(
            request.user_id,
            memory_action.value
        )
    elif memory_action.action == "update_goal":
        return {
            "message": "Do you want to update your career goal?",
            "current_goal": get_user_memory(request.user_id).get("career_goal"),
            "proposed_goal": memory_action.value,
            "requires_confirmation": True
        }

    # Retrieve conversation history
    history = get_conversation_history(
        request.user_id,
        request.conversation_id
    )
    summary = get_conversation_summary(
    request.user_id,
    request.conversation_id
)
    # Retrieve persistent user memory
    user_memory = get_user_memory(request.user_id)

    # Generate AI response
    response = generate_response(
        history,
        request.message,
        user_memory,
        summary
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
    # Automatically summarize older messages
    summary_result = summarize_old_messages(
        request.user_id,
        request.conversation_id
    )

    print("Automatic summarization result:", summary_result)

    return {
        "user_id": request.user_id,
        "conversation_id": request.conversation_id,
        "response": response
    }


@app.post(
    "/memory/update",
    responses={
        200: {
            "description": "Memory updated successfully."
        },
        400: {
            "description": "Invalid action, empty value, or memory update failed."
        },
        404: {
            "description": "User or interest not found."
        },
        422: {
            "description": "Request validation error."
        }
    }
)
def update_memory(request: MemoryUpdateRequest):

    if not request.value.strip():
        raise HTTPException(
            status_code=400,
            detail="Memory value cannot be empty."
        )

    if request.action == "add_interest":
        result = add_interest(request.user_id, request.value)

    elif request.action == "remove_interest":
        result = remove_interest(request.user_id, request.value)

    elif request.action == "update_goal":

        if not request.confirmed:
            return {
                "message": "Please confirm the career goal update.",
                "proposed_goal": request.value,
                "requires_confirmation": True
            }

        result = update_user_memory(
            request.user_id,
            "career_goal",
            request.value
        )

    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid memory action."
        )

    if not result:

        if not get_user_memory(request.user_id):
            raise HTTPException(
                status_code=404,
                detail=f"User '{request.user_id}' not found."
            )

        if request.action == "remove_interest":
            raise HTTPException(
                status_code=404,
                detail=f"Interest '{request.value}' not found."
            )

        raise HTTPException(
            status_code=400,
            detail="Memory update failed."
        )
    return {
        "message": "Memory updated successfully.",
        "memory": get_user_memory(request.user_id)
    }
