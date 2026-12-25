import json
from pathlib import Path

MEMORY_FILE = Path("data/memory.json")


def load_memory():
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}

def save_memory(memory):
    with open(MEMORY_FILE,"w") as file:
        json.dump(memory,file,indent=4)
        
def get_user_memory(user_id):
    memory=load_memory()
    return memory.get(user_id,{})


def add_user(user_id,user_data):
    memory=load_memory()
    memory[user_id]=user_data
    save_memory(memory)

    return memory
    
def update_user_memory(user_id,key,value):
    memory=load_memory()
    if user_id not in memory: 
        return False
    memory[user_id][key]=value
    save_memory(memory)
    
    return True

def delete_user(user_id):
    memory=load_memory()
    if user_id not in memory:
        return False
    memory.pop(user_id)
    save_memory(memory)
    return True
    

def add_interest(user_id,interest):
    memory=load_memory()
    if user_id not in memory:
        return False
    user_interests=memory[user_id]["interests"]
    if interest not in user_interests:
        user_interests.append(interest)
    save_memory(memory)
    return True

def remove_interest(user_id,interest):
    memory=load_memory()
    if user_id not in memory:
        return False
    user_interest=memory[user_id]["interests"]
    if interest not in user_interest:
        return False
    user_interest.remove(interest)
    save_memory(memory)
    return True
    
# add_interest("user_1", "Python")
# print(get_user_memory("user_1"))


# if __name__ == "__main__":
    
#     print("Before removal:")
#     print(get_user_memory("user_1"))

#     result = remove_interest("user_1", "LangChain")

#     print("\nRemoval successful:", result)
#     print("\nAfter removal:")
#     print(get_user_memory("user_1"))

# if __name__ == "__main__":
#     result = add_interest("user_1", "LangGraph")

#     print("Success:", result)
#     print(get_user_memory("user_1"))
# if __name__ == "__main__":
    
#     print("Before deletion:")
#     print(load_memory())

#     delete_user("user_2")

#     print("\nAfter deletion:")
#     print(load_memory())

# if __name__ == "__main__":
    
#     update_user_memory(
#         "user_1",
#         "career_goal",
#         "Senior AI Engineer"
#     )

#     print(get_user_memory("user_1"))
# if __name__ =="__main__":
#     memory=add_user(
#     "user_2",
#     {
#         "name": "Saran",
#         "interests": ["Django"],
#         "career_goal": "Backend Developer"
#     }
# )
#     print(load_memory())
    
    
# if __name__ == "__main__":
#     print(get_user_memory("user_1"))
#     print(get_user_memory("user_3"))
    
    
    
# if __name__ == "__main__":
#     memory = {
#         "user_1": {
#             "name": "Bharathi",
#             "interests": ["Python", "LangChain"],
#             "career_goal": "AI Engineer"
#         }
#     }

#     save_memory(memory)

#     print(load_memory())
# if __name__ == "__main__":
#     memory = load_memory()
#     print(memory)
    
    