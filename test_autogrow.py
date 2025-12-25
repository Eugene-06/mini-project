import unittest
from autogrow import get_micro_steps

class TestAutogrow(unittest.TestCase):

    def test_wake_up_earlier(self):
        goal = "wake up earlier"
        result = get_micro_steps(goal)
        self.assertIn("Set your alarm 15 minutes earlier than usual.", result)
        self.assertIn("You’ve got this! Small steps lead to big changes.", result)

    def test_read_more(self):
        goal = "read more"
        result = get_micro_steps(goal)
        self.assertIn("Choose a book that genuinely interests you.", result)
        self.assertIn("You’ve got this! Small steps lead to big changes.", result)

    def test_exercise_more(self):
        goal = "exercise more"
        result = get_micro_steps(goal)
        self.assertIn("Start with a 10-minute walk or a few stretches.", result)
        self.assertIn("You’ve got this! Small steps lead to big changes.", result)

    def test_generic_goal(self):
        goal = "learn a new skill"
        result = get_micro_steps(goal)
        self.assertIn("Break your goal into smaller, manageable tasks.", result)
        self.assertIn("You’ve got this! Small steps lead to big changes.", result)

if __name__ == '__main__':
    unittest.main()
