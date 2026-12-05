import unittest

from src.agents.research_agent import create_research_agent


class TestResearchAgent(unittest.TestCase):

    def test_research_agent_creation(self):
        agent = create_research_agent()
        self.assertIsNotNone(agent)


if __name__ == "__main__":
    unittest.main()