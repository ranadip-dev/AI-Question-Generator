"""
Input handler module.

Handles all user input with validation and error handling.
Prevents crashes from invalid input.
"""

from config import MIN_QUESTIONS, MAX_QUESTIONS, DIFFICULTIES


def get_topic() -> str:
    """Prompt the user for a topic.

    Returns:
        A non-empty topic string.
    """
    while True:
        topic = input("  Enter topic: ").strip()
        if topic:
            return topic
        print("  Please enter a valid topic (cannot be empty).")
        print()


def get_difficulty() -> str:
    """Prompt the user to select a difficulty level.

    Returns:
        The selected difficulty string ('Easy', 'Medium', or 'Hard').
    """
    print()
    print("  Select Difficulty:")
    print()
    for i, diff in enumerate(DIFFICULTIES, start=1):
        print(f"    {i}. {diff}")
    print()

    while True:
        choice_str = input("  Enter choice (1-3): ").strip()
        try:
            choice = int(choice_str)
            if 1 <= choice <= len(DIFFICULTIES):
                return DIFFICULTIES[choice - 1]
        except ValueError:
            pass
        print(f"  Invalid input. Please enter a number between 1 and {len(DIFFICULTIES)}.")
        print()


def get_question_count() -> int:
    """Prompt the user for the number of questions to generate.

    Returns:
        An integer between MIN_QUESTIONS and MAX_QUESTIONS.
    """
    while True:
        count_str = input(
            f"  Enter number of questions ({MIN_QUESTIONS}-{MAX_QUESTIONS}): "
        ).strip()
        try:
            count = int(count_str)
            if MIN_QUESTIONS <= count <= MAX_QUESTIONS:
                return count
        except ValueError:
            pass
        print(
            f"  Invalid input. Please enter a number between "
            f"{MIN_QUESTIONS} and {MAX_QUESTIONS}."
        )
        print()


def get_menu_choice(max_value: int) -> int:
    """Prompt the user for a menu selection.

    Args:
        max_value: The highest valid menu option number.

    Returns:
        The selected integer choice.
    """
    while True:
        choice_str = input("  Select option: ").strip()
        try:
            choice = int(choice_str)
            if 1 <= choice <= max_value:
                return choice
        except ValueError:
            pass
        print(f"  Invalid input. Please enter a number between 1 and {max_value}.")
        print()


def get_save_choice() -> int:
    """Prompt the user for how to save generated questions.

    Returns:
        1 for TXT, 2 for JSON, 3 for Don't Save.
    """
    print()
    print("  Save generated questions?")
    print()
    print("    1. TXT")
    print("    2. JSON")
    print("    3. Don't Save")
    print()

    return get_menu_choice(3)
