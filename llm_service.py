from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=api_key
)

def generate_response(conversation_history, user_message):
    
    messages = [
        SystemMessage(
            content="You are a helpful AI personal assistant. Answer clearly and accurately."
        )
    ]

    for message in conversation_history:

        if message["role"] == "user":
            messages.append(
                HumanMessage(content=message["content"])
            )

        elif message["role"] == "assistant":
            messages.append(
                AIMessage(content=message["content"])
            )

    messages.append(HumanMessage(content=user_message))

    response = llm.invoke(messages)

    return response.content