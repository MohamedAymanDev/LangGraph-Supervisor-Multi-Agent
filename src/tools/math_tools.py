from langchain_core.tools import tool


@tool
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


@tool
def divide(a: float, b: float) -> float | str:
    """Divide the first number by the second number."""

    if b == 0:
        return "Error: Division by zero is not allowed."

    return a / b