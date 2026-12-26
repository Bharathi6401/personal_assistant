import json
from pathlib import Path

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


# if __name__ == "__main__":
    
#     user_id = "user_1"
#     conversation_id = "conversation_101"

#     add_message(
#         user_id,
#         conversation_id,
#         "user",
#         "What is LangGraph?"
#     )

#     add_message(
#         user_id,
#         conversation_id,
#         "assistant",
#         "LangGraph is a framework for building stateful AI workflows."
#     )

#     history = get_conversation_history(
#         user_id,
#         conversation_id
#     )

#     print(history)

# if __name__ == "__main__":
    
#     history = get_conversation_history(
#         "user_1",
#         "conversation_101"
#     )

#     print(history)
if __name__ == "__main__":
    result = update_conversation_summary(
        "user_1",
        "multi_message_001",
        "User is building a Technical Documentation Assistant using Python, LangChain, LangGraph and ChromaDB."
    )

    print("Summary updated:", result)

    summary = get_conversation_summary(
        "user_1",
        "multi_message_001"
    )

    print("Saved summary:", summary)