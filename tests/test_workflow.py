import unittest

from src.supervisor import create_supervisor_workflow


class TestSupervisorWorkflow(unittest.TestCase):

    def test_workflow_creation(self):
        app = create_supervisor_workflow()
        self.assertIsNotNone(app)


if __name__ == "__main__":
    unittest.main()