from uuid import uuid4

from src.supervisor import create_supervisor_workflow
from src.logger import logger


def main():
    logger.info("Starting LangGraph Supervisor Multi-Agent System")

    print("=" * 55)
    print("       LangGraph Supervisor Multi-Agent System")
    print("=" * 55)

    print("Available Agents:")
    print("- Research Agent: Research and Weather")
    print("- Math Agent: Mathematical Calculations")

    print("\nConversation Memory: Enabled")
    print("Logging: Enabled")
    print("Type 'new' to start a new conversation.")
    print("Type 'exit' to quit.\n")

    app = create_supervisor_workflow()

    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    logger.info("Supervisor workflow initialized successfully")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                logger.info("User exited the application")
                print("Goodbye!")
                break

            if user_input.lower() == "new":
                thread_id = str(uuid4())

                config = {
                    "configurable": {
                        "thread_id": thread_id
                    }
                }

                logger.info("New conversation started")
                print("\nStarted a new conversation.\n")
                continue

            if not user_input:
                continue

            logger.info("Processing user request")

            result = app.invoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                },
                config=config
            )

            response = result["messages"][-1].content

            print("\nAssistant:", response)
            print()

            logger.info("Request completed successfully")

        except KeyboardInterrupt:
            logger.info("Application interrupted by user")
            print("\nGoodbye!")
            break

        except Exception:
            logger.exception("An error occurred while processing the request")
            print("\nSomething went wrong. Check logs/app.log for details.\n")


if __name__ == "__main__":
    main()