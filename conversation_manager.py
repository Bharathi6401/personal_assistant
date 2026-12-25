import json
from pathlib import Path

CONVERSATION_FILE=Path("data/conversation.json")

def load_conversation():
    if not CONVERSATION_FILE.exists():
        return {}
    with open(CONVERSATION_FILE,"r",encoding="utf=8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}
        
def save_conversation(conversations):
    with open(CONVERSATION_FILE,"w",encoding="utf-8") as file:
        json.dump(conversations,file,indent=4)
        

def get_coversation(user_id,conversation_id):
    conversations=load_conversation()
    user_conversations=conversations.get(user_id,{})
    return user_conversations.get(conversation_id,[])


def add_message(user_id,conversation_id,role,content):
    conversations=load_conversation()
    if user_id not in conversations:
        conversations[user_id]={}
        
    if conversation_id not in conversations[user_id]:
        conversations[user_id][conversation_id]=[]
    
    conversations[user_id][conversation_id].append({
        "role":role,
        "content":content
    })
    save_conversation(conversations)
    
def get_conversation_history(user_id,conversation_id):
    messages=get_coversation(user_id,conversation_id)
    return messages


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
    
    # add_message(
    #     "user_2",
    #     "conversation_201",
    #     "user",
    #     "Explain Python decorators."
    # )

    user_1_history = get_conversation_history(
        "user_1",
        "conversation_101"
    )

    user_2_history = get_conversation_history(
        "user_2",
        "conversation_201"
    )

    print("User 1 history:", user_1_history)
    print("User 2 history:", user_2_history)