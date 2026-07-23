from google import genai
from google.genai import types

from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

calculator_tool = types.FunctionDeclaration(
    name="calculator",
    description="Perform mathematical calculations.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "expression": {
                "type": "STRING",
                "description": "The mathematical expression to evaluate."
            }
        },
        "required": ["expression"]
    }
)

time_tool = types.FunctionDeclaration(
    name="get_time",
    description="Get the current local time.",
    parameters={
        "type": "OBJECT",
        "properties": {}
    }
)

weather_tool = types.FunctionDeclaration(
    name="get_weather",
    description="Get the current weather for a city.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "city": {
                "type": "STRING",
                "description": "City name"
            }
        },
        "required": ["city"]
    }
)

tools = types.Tool(
    function_declarations=[
        calculator_tool,
        time_tool,
        weather_tool,
    ]
)