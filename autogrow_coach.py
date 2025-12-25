
import sys

def generate_coaching_plan(goal: str) -> dict:
    """
    Generates a coaching plan for a given goal.

    Args:
        goal: The user's goal.

    Returns:
        A dictionary containing actionable steps, a motivational message, and a tip.
    """
    plans = {
        "Wake up earlier": {
            "Actionable Steps": [
                "Set your alarm 15 minutes earlier than usual.",
                "Place your alarm across the room so you must get up.",
                "Prepare your clothes the night before.",
                "Drink a glass of water immediately after waking.",
                "Stretch for 5 minutes to energize yourself.",
            ],
            "Motivation Message": "You’re off to a great start! Every small step counts.",
            "Tip": "Track your wake-up time daily to build a streak and stay consistent.",
        },
        "Learn a new skill": {
            "Actionable Steps": [
                "Dedicate 30 minutes today to practice or study.",
                "Find a high-quality online tutorial or course.",
                "Break down the skill into smaller, manageable parts.",
                "Practice one small part of the skill today.",
                "Share what you've learned with someone.",
            ],
            "Motivation Message": "Every expert was once a beginner. Keep learning and growing!",
            "Tip": "Consistency is more important than intensity. A little bit of practice every day goes a long way.",
        },
        "Eat healthier": {
            "Actionable Steps": [
                "Plan your meals for the rest of the day.",
                "Include at least one serving of vegetables in your next meal.",
                "Drink a glass of water before your next meal.",
                "Swap a sugary snack for a piece of fruit.",
                "Read the nutrition labels on the food you eat today.",
            ],
            "Motivation Message": "Your health is an investment, not an expense. You're making a great choice!",
            "Tip": "Keep healthy snacks easily accessible to avoid temptation.",
        },
        "default": {
            "Actionable Steps": [
                "Break your goal into smaller, manageable tasks.",
                "Schedule time in your calendar to work on your goal.",
                "Identify potential obstacles and plan how to overcome them.",
                "Find someone to keep you accountable.",
                "Reward yourself for making progress.",
            ],
            "Motivation Message": "You have the power to create the life you desire. Start today!",
            "Tip": "Use a journal to track your progress and reflect on your journey.",
        },
    }
    return plans.get(goal, plans["default"])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        goal = sys.argv[1]
        plan = generate_coaching_plan(goal)

        print("Actionable Steps:")
        for i, step in enumerate(plan["Actionable Steps"], 1):
            print(f"{i}. {step}")

        print("\nMotivation Message:")
        print(plan["Motivation Message"])

        print("\nTip:")
        print(plan["Tip"])
    else:
        print("Please provide a goal. For example: python autogrow_coach.py \"Wake up earlier\"")
