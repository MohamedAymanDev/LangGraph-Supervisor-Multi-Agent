from langchain.agents import create_agent

from src.llm import get_llm
from src.tools.math_tools import add, multiply, divide


def create_math_agent():
    """Create an agent specialized in mathematical calculations."""

    return create_agent(
        model=get_llm(),
        tools=[
            add,
            multiply,
            divide,
        ],
        system_prompt=(
            "You are a mathematical assistant. "
            "Your job is to solve mathematical problems accurately. "
            "Always use the provided tools for calculations. "
            "Never calculate results mentally. "
            "Explain the final result clearly."
        ),
        name="math_agent",
    )