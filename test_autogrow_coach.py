
import unittest
from autogrow_coach import generate_coaching_plan

class TestAutogrowCoach(unittest.TestCase):

    def test_generate_coaching_plan_wake_up_earlier(self):
        goal = "Wake up earlier"
        expected_plan = {
            "Actionable Steps": [
                "Set your alarm 15 minutes earlier than usual.",
                "Place your alarm across the room so you must get up.",
                "Prepare your clothes the night before.",
                "Drink a glass of water immediately after waking.",
                "Stretch for 5 minutes to energize yourself.",
            ],
            "Motivation Message": "You’re off to a great start! Every small step counts.",
            "Tip": "Track your wake-up time daily to build a streak and stay consistent.",
        }
        self.assertEqual(generate_coaching_plan(goal), expected_plan)

    def test_generate_coaching_plan_default(self):
        goal = "an unknown goal"
        expected_plan = {
            "Actionable Steps": [
                "Break your goal into smaller, manageable tasks.",
                "Schedule time in your calendar to work on your goal.",
                "Identify potential obstacles and plan how to overcome them.",
                "Find someone to keep you accountable.",
                "Reward yourself for making progress.",
            ],
            "Motivation Message": "You have the power to create the life you desire. Start today!",
            "Tip": "Use a journal to track your progress and reflect on your journey.",
        }
        self.assertEqual(generate_coaching_plan(goal), expected_plan)

if __name__ == '__main__':
    unittest.main()
