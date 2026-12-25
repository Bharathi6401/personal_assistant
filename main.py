from memory_extractor import extract_memory_action
from memory_manager import add_interest,remove_interest,update_user_memory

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

if __name__ == "__main__":
    
    user_id = "user_1"

    message = "What is the weather today?"
    result = handle_memory_action(user_id, message)

    print("Memory updated:", result)