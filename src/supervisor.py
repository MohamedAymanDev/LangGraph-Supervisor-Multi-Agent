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

            "After an agent completes its task, carefully read its response. "

            "IMPORTANT RULES: "
            "Never return tool calls or transfer instructions as your final answer. "
            "Never repeat previous delegation messages. "
            "Always provide the actual result returned by the worker agent. "
            "If the worker has already answered the question, "
            "return that answer directly without delegating again. "

            "For tasks requiring multiple specialists, coordinate them "
            "to provide a complete answer. "

            "Return only the final answer clearly to the user."
        ),
        output_mode="last_message",
    )

    memory = InMemorySaver()

    return workflow.compile(checkpointer=memory)