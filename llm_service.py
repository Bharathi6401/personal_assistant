
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage
)
from groq import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    BadRequestError
)
import os

from tools import add, subtract, multiply, divide


# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")


# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=api_key,
    timeout=20,
    max_retries=0
)


# Register mathematical tools
tools = [add, subtract, multiply, divide]

llm_with_tools = llm.bind_tools(tools)


# Map tool names to Python functions
tool_map = {
    tool.name: tool
    for tool in tools
}


def generate_response(conversation_history, user_message, user_memory, conversation_summary):
    # Create system prompt with persistent user memory
    system_message = SystemMessage(
        content=f"""
You are a helpful personal AI assistant.

USER'S SAVED INFORMATION:
{user_memory}
CONVERSATION SUMMARY:
{conversation_summary}
MEMORY INSTRUCTIONS:
1. Use the saved information when answering questions about the user.
2. Do not invent personal information.
3. If information is unavailable, ask the user.
4. Respect the latest information provided by the user.

MATHEMATICAL TOOL INSTRUCTIONS:
1. You MUST use tools for every mathematical calculation.
2. Never calculate mathematical results yourself.
3. If multiple calculations are required, execute tools in the correct sequence.
4. Use the previous tool result as input for the next tool call.
5. Only provide the final answer after receiving tool results.

You have access to add, subtract, multiply, and divide tools.
Answer clearly and accurately.
"""
    )

    messages = [system_message]

    # Load previous conversation
    for message in conversation_history:

        if message["role"] == "user":
            messages.append(
                HumanMessage(content=message["content"])
            )

        elif message["role"] == "assistant":
            messages.append(
                AIMessage(content=message["content"])
            )

    # Add current user message
    messages.append(
        HumanMessage(content=user_message)
    )

    try:

        # Ask LLM whether tools are required
        response = llm_with_tools.invoke(messages)

        # Execute requested tools
        while response.tool_calls:

            messages.append(response)

            for tool_call in response.tool_calls:

                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                tool_call_id = tool_call["id"]

                # Check whether the requested tool exists
                try:
                    selected_tool = tool_map[tool_name]

                except KeyError:
                    result = f"Unknown tool requested: {tool_name}"

                else:
                    # Execute the selected tool
                    try:
                        print(
                            f"Tool called: {tool_name}, "
                            f"Arguments: {tool_args}"
                        )

                        result = selected_tool.invoke(tool_args)

                    except Exception as e:
                        result = f"Tool execution failed: {str(e)}"
                        print(result)

                # Return tool result or error to LLM
                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_call_id
                    )
                )

            # Send tool results back to LLM
            response = llm_with_tools.invoke(messages)

        return response.content

    except AuthenticationError:
        return "Authentication failed. Please check your Groq API key."

    except RateLimitError:
        return "Groq API rate limit exceeded. Please try again later."

    except APITimeoutError:
        return "Groq API request timed out. Please try again."

    except APIConnectionError:
        return "Unable to connect to Groq. Please check your internet connection."

    except BadRequestError:
        return "Groq rejected the request. Please check the request and tool configuration."

    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return "Something went wrong while generating the response. Please try again."


# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
# import os
# from tools import add, subtract, multiply, divide

# load_dotenv()

# api_key = os.getenv("GROQ_API_KEY")

# llm = ChatGroq(
#     model="openai/gpt-oss-20b",
#     temperature=0,
#     api_key=api_key
# )
# tools = [add, subtract, multiply, divide]
# llm_with_tools = llm.bind_tools(tools)
# def generate_response(conversation_history, user_message):
    
#     messages = [
#         SystemMessage(
#             content="You are a helpful AI personal assistant. Answer clearly and accurately."
#         )
#     ]

#     for message in conversation_history:

#         if message["role"] == "user":
#             messages.append(
#                 HumanMessage(content=message["content"])
#             )

#         elif message["role"] == "assistant":
#             messages.append(
#                 AIMessage(content=message["content"])
#             )

#     messages.append(HumanMessage(content=user_message))

#     response = llm.invoke(messages)

#     return response.content