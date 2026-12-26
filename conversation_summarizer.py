
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=api_key,
    timeout=20,
    max_retries=0
)


def generate_conversation_summary(existing_summary, messages):

    # Limit each message to 300 characters
    conversation_text = "\n".join(
        f"{message['role']}: {message['content'][:300]}"
        for message in messages
    )

    prompt = f"""
You are a conversation summarization assistant.

Existing conversation summary:
{existing_summary}

New conversation messages:
{conversation_text}

Create a concise summary that preserves:
1. Important facts shared by the user.
2. Project names and goals.
3. Important decisions and preferences.
4. Relevant technical details.

Combine the existing summary with the new messages.
Do not invent information.
Return only the updated summary.
"""

    response = llm.invoke([
        SystemMessage(
            content="You summarize conversations accurately."
        ),
        HumanMessage(content=prompt)
    ])

    return response.content


if __name__ == "__main__":

    test_messages = [
        {
            "role": "user",
            "content": "I am building a Technical Documentation Assistant."
        },
        {
            "role": "assistant",
            "content": "That project can use Python, LangChain, LangGraph and ChromaDB."
        },
        {
            "role": "user",
            "content": "I want to use FastAPI for the backend."
        }
    ]

    summary = generate_conversation_summary(
        "",
        test_messages
    )

    print("Generated Summary:")
    print(summary)
