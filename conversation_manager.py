import json
from pathlib import Path
from conversation_summarizer import generate_conversation_summary

CONVERSATION_FILE=Path("data/conversation.json")

def load_conversation():
    if not CONVERSATION_FILE.exists():
        return {}
    with open(CONVERSATION_FILE,"r",encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}
        
def save_conversation(conversations):
    with open(CONVERSATION_FILE,"w",encoding="utf-8") as file:
        json.dump(conversations,file,indent=4)

def migrate_conversations():
    conversations = load_conversation()

    for user_id, user_conversations in conversations.items():
        for conversation_id, conversation in user_conversations.items():

            if isinstance(conversation, list):
                user_conversations[conversation_id] = {
                    "summary": "",
                    "messages": conversation
                }

    save_conversation(conversations)
    print("Conversation migration completed.")

def get_coversation(user_id,conversation_id):
    conversations=load_conversation()
    user_conversations=conversations.get(user_id,{})
    conversation = user_conversations.get(conversation_id, {})
    return conversation.get("messages", [])

def get_conversation_summary(user_id, conversation_id):
    conversations = load_conversation()

    user_conversations = conversations.get(user_id, {})
    conversation = user_conversations.get(conversation_id, {})

    return conversation.get("summary", "")


def update_conversation_summary(user_id, conversation_id, summary):
    conversations = load_conversation()

    user_conversations = conversations.get(user_id, {})
    conversation = user_conversations.get(conversation_id)

    if conversation is None:
        return False

    conversation["summary"] = summary

    save_conversation(conversations)
    return True



# def add_message(user_id,conversation_id,role,content):
#     conversations=load_conversation()
#     if user_id not in conversations:
#         conversations[user_id]={}
        
#     if conversation_id not in conversations[user_id]:
#         conversations[user_id][conversation_id]=[]
    
#     conversations[user_id][conversation_id].append({
#         "role":role,
#         "content":content
#     })
#     save_conversation(conversations)
    
def add_message(user_id, conversation_id, role, content):
    conversations = load_conversation()

    if user_id not in conversations:
        conversations[user_id] = {}

    if conversation_id not in conversations[user_id]:
        conversations[user_id][conversation_id] = {
            "summary": "",
            "messages": []
        }

    conversation = conversations[user_id][conversation_id]

    # Handle existing conversations stored as lists
    if isinstance(conversation, list):
        conversation = {
            "summary": "",
            "messages": conversation
        }
        conversations[user_id][conversation_id] = conversation

    conversation["messages"].append({
        "role": role,
        "content": content
    })

    save_conversation(conversations)
def get_conversation_history(user_id, conversation_id, limit=10):
    messages = get_coversation(user_id, conversation_id)
    return messages[-limit:]

def get_messages_for_summarization(user_id, conversation_id):
    messages = get_coversation(user_id, conversation_id)

    if len(messages) <= 10:
        return None, messages

    older_messages = messages[:-5]
    recent_messages = messages[-5:]

    return older_messages, recent_messages
def save_summarized_conversation(
    user_id,
    conversation_id,
    summary,
    recent_messages
):
    conversations = load_conversation()

    if user_id not in conversations:
        return False

    conversation = conversations[user_id].get(conversation_id)

    if conversation is None:
        return False

    if isinstance(conversation, list):
        conversation = {
            "summary": "",
            "messages": conversation
        }

    conversation["summary"] = summary
    conversation["messages"] = recent_messages

    conversations[user_id][conversation_id] = conversation

    save_conversation(conversations)

    return True



def summarize_old_messages(user_id, conversation_id):
    older_messages, recent_messages = get_messages_for_summarization(
        user_id, conversation_id
    )

    if older_messages is None:
        return False

    existing_summary = get_conversation_summary(user_id, conversation_id)

    try:
        new_summary = generate_conversation_summary(
            existing_summary,
            older_messages
        )

        return save_summarized_conversation(
            user_id,
            conversation_id,
            new_summary,
            recent_messages
        )

    except Exception as e:
        print("Summarization failed:", e)
        return False
if __name__ == "__main__":

    result = summarize_old_messages(
        "user_1",
        "multi_message_001"
    )

    if result:
        print("Conversation summarized successfully!")
    else:
        print("No summarization required.")

    print("\nUpdated Summary:")
    print(
        get_conversation_summary(
            "user_1",
            "multi_message_001"
        )
    )

    print("\nRemaining Messages:")
    print(
        get_coversation(
            "user_1",
            "multi_message_001"
        )
    )