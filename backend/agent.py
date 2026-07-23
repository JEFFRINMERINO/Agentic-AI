from google.genai import types

from gemini_client import client, tools
from tools import calculator, get_time, get_weather
from memory import memory


def run_agent(user_message: str) -> str:
    # Save user message
    memory.add_user_message(user_message)

    # Build conversation history
    conversation = ""

    for message in memory.get_history():
        conversation += (
            f"{message['role'].capitalize()}: "
            f"{message['content']}\n"
        )

    # Send conversation to Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=conversation,
        config=types.GenerateContentConfig(
            tools=[tools]
        )
    )

    # Check if Gemini wants to call a tool
    if (
        response.candidates
        and response.candidates[0].content.parts
        and hasattr(response.candidates[0].content.parts[0], "function_call")
        and response.candidates[0].content.parts[0].function_call
    ):
        function_call = response.candidates[0].content.parts[0].function_call

        name = function_call.name
        args = dict(function_call.args)

        if name == "calculator":
            result = calculator(args["expression"])

        elif name == "get_time":
            result = get_time()

        elif name == "get_weather":
            result = get_weather(args["city"])

        else:
            result = "Unknown tool."

        final_response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=f"""
User Question:
{user_message}

Tool Used:
{name}

Tool Result:
{result}

Using this tool result, answer the user's question naturally.
"""
        )

        memory.add_assistant_message(final_response.text)
        return final_response.text

    # No tool was needed
    memory.add_assistant_message(response.text)
    return response.text