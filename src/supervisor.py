from langgraph_supervisor import create_supervisor
from langgraph.checkpoint.memory import InMemorySaver

from src.llm import get_llm
from src.agents.research_agent import create_research_agent
from src.agents.math_agent import create_math_agent


def create_supervisor_workflow():
    """Create the supervisor workflow with specialized agents."""

    research_agent = create_research_agent()
    math_agent = create_math_agent()

    workflow = create_supervisor(
        agents=[
            research_agent,
            math_agent,
        ],
        model=get_llm(),
        prompt=(
            "You are a supervisor managing a team of specialized agents. "
            "Delegate research and weather tasks to research_agent. "
            "Delegate mathematical calculations to math_agent. "
            "Choose the most suitable agent for each task. "
            "For tasks requiring multiple specialists, coordinate them "
            "to provide a complete answer. "
            "Return the final answer clearly to the user."
        ),
        output_mode="last_message",
    )

    memory = InMemorySaver()

    return workflow.compile(checkpointer=memory)