from langchain.agents import create_agent

from src.llm import get_llm
from src.tools.research_tools import get_weather, search_wikipedia


def create_research_agent():
    """Create an agent specialized in research tasks."""

    return create_agent(
        model=get_llm(),
        tools=[
            search_wikipedia,
            get_weather,
        ],
        system_prompt=(
            "You are a research assistant. "
            "Your job is to search for accurate information "
            "and answer questions clearly. "
            "Use Wikipedia for general knowledge questions "
            "and Open-Meteo for weather questions. "
            "Always use the available tools when external information is needed. "
            "Never invent information."
        ),
        name="research_agent",
    )