from typing import Literal
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=api_key
)

class MemoryAction(BaseModel):
    action: Literal["add_interest","remove_interest","update_goal","none"]
    value: str | None=None
    


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a memory extraction assistant.

        Analyze the user's message and identify the memory action.

        Rules:
        1. If the user expresses a new interest, use add_interest.
        2. If the user wants to remove an existing interest, use remove_interest.
        3. If the user updates their career goal, use update_goal.
        4. If no memory action is required, use none.

        Extract only the relevant value.
        Do not invent information.
        """
    ),
    ("human", "{user_message}")
])
strutured_llm=llm.with_structured_output(MemoryAction,method="json_schema")
memory_chain=prompt | strutured_llm

def extract_memory_action(user_message):
    result=memory_chain.invoke({"user_message":user_message})
    return result

if __name__ == "__main__":
    
    test_messages = [
        "I'm interested in LangGraph",
        "Remove Python from my interests",
        "My career goal is to become a Senior AI Engineer",
        "What is the weather today?"
    ]

    for message in test_messages:
        result = extract_memory_action(message)

        print("\nUser:", message)
        print("Action:", result.action)
        print("Value:", result.value)