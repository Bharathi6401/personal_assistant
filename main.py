
from memory_extractor import extract_memory_action
from memory_manager import (
    add_interest,
    remove_interest,
    update_user_memory,
    get_user_memory
)

from llm_service import generate_response
from conversation_manager import (
    add_message,
    get_conversation_history,
    get_conversation_summary,
    summarize_old_messages
)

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

        elif confirmation.strip().lower() == "no":
            print(
                "Career goal update cancelled. "
                "Your existing goal is unchanged."
            )
            return "cancelled"

        else:
            print(
                "Invalid choice. Career goal was not updated."
            )
            return "cancelled"

    return False


if __name__ == "__main__":

    user_id = input("Enter user_id: ")
    conversation_id = "multi_message_001"

    message = input("You: ")

    if not message.strip():
        print("Message cannot be empty.")
        exit()

    # Step 1: Retrieve conversation history
    history = get_conversation_history(
        user_id,
        conversation_id
    )

    # Step 2: Retrieve conversation summary
    summary = get_conversation_summary(
        user_id,
        conversation_id
    )

    # Step 3: Retrieve persistent memory
    user_memory = get_user_memory(user_id)

    if not user_memory:
        print("User not found.")
        exit()

    print("User Memory:", user_memory)

    # Step 4: Handle memory action
    result = handle_memory_action(
        user_id,
        message
    )

    if result == "cancelled":

        print("Memory update was cancelled.")

        user_memory = get_user_memory(user_id)

        response = (
            f"Your career goal remains "
            f"{user_memory.get('career_goal')}."
        )

    else:

        if result is True:
            print("Memory updated successfully.")

        # Refresh memory after a possible update
        user_memory = get_user_memory(user_id)

        # Step 5: Generate AI response
        response = generate_response(
            history,
            message,
            user_memory,
            summary
        )

    print("Assistant:", response)

    # Step 6: Save conversation
    add_message(
        user_id,
        conversation_id,
        "user",
        message
    )

    add_message(
        user_id,
        conversation_id,
        "assistant",
        response
    )

# Automatically summarize older messages
    summarize_old_messages(
        user_id,
        conversation_id
    )
