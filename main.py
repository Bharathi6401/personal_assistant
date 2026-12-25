from memory_extractor import extract_memory_action
from memory_manager import add_interest,remove_interest,update_user_memory
from conversation_manager import (
    add_message,
    get_conversation_history
)

from llm_service import generate_response

def handle_memory_action(user_id, user_message):
    
    result = extract_memory_action(user_message)

    if result.action == "add_interest":
        return add_interest(user_id, result.value)

    elif result.action == "remove_interest":
        return remove_interest(user_id, result.value)

    elif result.action == "update_goal":
        print(f"Your new career goal is: {result.value}")
        confirmation = input("Do you want to update it? (yes/no): ")

        if confirmation.strip().lower() == "yes":
            return update_user_memory(
                user_id,
                "career_goal",
                result.value
            )

        return False

    return False

# if __name__ == "__main__":
    
#     user_id = "user_1"

#     message = "What is the weather today?"
#     result = handle_memory_action(user_id, message)

#     print("Memory updated:", result)
if __name__ == "__main__":
    
    user_id = "user_1"
    conversation_id = "conversation_101"

    message = input("You: ")

    if not message.strip():
        print("Message cannot be empty.")
        exit()

    # Step 1: Retrieve previous conversation
    history = get_conversation_history(
        user_id,
        conversation_id
    )

    # Step 2: Extract and handle memory action
    result = handle_memory_action(user_id, message)

    print("Memory updated:", result)

    # Step 3: Generate AI response using conversation history
    response = generate_response(history, message)

    print("Assistant:", response)

    # Step 4: Save user message
    add_message(
        user_id,
        conversation_id,
        "user",
        message
    )

    # Step 5: Save assistant response
    add_message(
        user_id,
        conversation_id,
        "assistant",
        response
    )
    
