def get_micro_steps(goal):
    """
    Analyzes the user's goal and provides a set of 3-5 actionable micro-steps.
    """
    goal = goal.lower()

    goal_steps = {
        "wake up earlier": [
            "Set your alarm 15 minutes earlier than usual.",
            "Place your alarm across the room so you must get up to turn it off.",
            "Prepare your clothes the night before.",
            "Drink a glass of water right after waking up.",
            "Take 5 deep breaths and stretch to energize yourself."
        ],
        "read more": [
            "Choose a book that genuinely interests you.",
            "Set aside 15-20 minutes for reading in your daily schedule.",
            "Find a comfortable and quiet reading spot.",
            "Keep your book visible to remind you to read.",
            "Join a book club or reading challenge to stay motivated."
        ],
        "exercise more": [
            "Start with a 10-minute walk or a few stretches.",
            "Choose an activity you enjoy to make it fun.",
            "Schedule your workouts like appointments.",
            "Find a workout buddy to keep you accountable.",
            "Celebrate your progress, no matter how small."
        ]
    }

    generic_steps = [
        "Break your goal into smaller, manageable tasks.",
        "Identify the first small step you can take today.",
        "Schedule a specific time to work on this step.",
        "Gather any necessary resources or information.",
        "Visualize yourself successfully completing the step."
    ]

    steps = generic_steps
    for keyword, specific_steps in goal_steps.items():
        if keyword in goal:
            steps = specific_steps
            break

    encouragement = "You’ve got this! Small steps lead to big changes."

    formatted_steps = [f"{i}. {step}" for i, step in enumerate(steps, 1)]
    response = "\n".join(formatted_steps)
    response += f"\nEncouragement: “{encouragement}”"

    return response

if __name__ == "__main__":
    user_goal = input("What is your goal or habit for today? ")
    steps = get_micro_steps(user_goal)
    print(steps)
