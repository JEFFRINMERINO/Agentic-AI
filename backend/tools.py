from datetime import datetime


def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression.
    Example:
    Input: "25 + 10"
    Output: "35"
    """

    try:
        result = eval(expression)
        return f"The answer is: {result}"
    except Exception:
        return "Invalid mathematical expression."


def get_time() -> str:
    """
    Returns the current system time.
    """

    current_time = datetime.now().strftime("%I:%M:%S %p")
    return f"Current Time: {current_time}"


def get_weather(city: str) -> str:
    """
    Dummy weather function.
    Later we will connect a real weather API.
    """

    return f"The weather in {city} is Sunny ☀️ (Demo Data)"