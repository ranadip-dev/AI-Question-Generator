"""
AI Question Generator — Main Application.

A terminal-based Python application that generates educational
questions using the Groq AI API.
"""

import sys

from utils.terminal_ui import (
    show_banner,
    show_menu,
    show_success,
    show_error,
    show_info,
    show_goodbye,
    show_generation_summary,
    ProgressIndicator,
)
from utils.input_handler import (
    get_topic,
    get_difficulty,
    get_question_count,
    get_menu_choice,
    get_save_choice,
)
from utils.file_handler import save_as_txt, save_as_json
from formatter import format_questions
from config import validate_api_key


# Session state
_last_generated: dict | None = None


def main() -> None:
    """Run the main application loop."""
    global _last_generated

    # Ensure stdout handles UTF-8 on Windows terminal without charmap encoding errors
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    show_banner()

    # Check API key early
    if not validate_api_key():
        show_error(
            "GROQ_API_KEY is not configured.\n\n"
            "  Please create a .env file in the project root and add:\n\n"
            "    GROQ_API_KEY=your_api_key_here\n\n"
            "  Then restart the application."
        )
        sys.exit(1)

    # Lazy import to avoid errors when API key is missing
    from question_generator import QuestionGenerator

    try:
        generator = QuestionGenerator()
    except ValueError as e:
        show_error(str(e))
        sys.exit(1)

    while True:
        show_menu()
        choice = get_menu_choice(6)

        if choice == 1:
            _generate_flow(generator, "mcq")
        elif choice == 2:
            _generate_flow(generator, "short")
        elif choice == 3:
            _generate_flow(generator, "mixed")
        elif choice == 4:
            _view_last()
        elif choice == 5:
            _save_flow()
        elif choice == 6:
            show_goodbye()
            break


def _generate_flow(generator, question_type: str) -> None:
    """Handle the full question generation flow.

    Args:
        generator: The QuestionGenerator instance.
        question_type: 'mcq', 'short', or 'mixed'.
    """
    global _last_generated

    type_labels = {"mcq": "MCQs", "short": "Short Questions", "mixed": "Mixed Questions"}
    print(f"\n  --- Generate {type_labels.get(question_type, question_type)} ---\n")

    topic = get_topic()
    difficulty = get_difficulty()
    count = get_question_count()

    print()
    progress = ProgressIndicator("Generating questions using Groq AI")
    progress.start()

    try:
        data = generator.generate_questions(
            topic=topic,
            question_type=question_type,
            difficulty=difficulty,
            count=count,
        )
        progress.stop()

        _last_generated = data

        show_success("Questions generated successfully!")
        show_generation_summary(
            topic=data.get("topic", topic),
            difficulty=data.get("difficulty", difficulty),
            count=len(data.get("questions", [])),
        )

        # Display questions
        formatted = format_questions(data)
        print(formatted)

        # Offer to save
        save_choice = get_save_choice()
        _handle_save(save_choice, data)

    except RuntimeError as e:
        progress.stop()
        show_error(str(e))
    except Exception as e:
        progress.stop()
        error_msg = str(e)
        if "authentication" in error_msg.lower() or "api key" in error_msg.lower():
            show_error(
                "Invalid Groq API key.\n\n"
                "  Please check the GROQ_API_KEY in your .env file."
            )
        elif "rate limit" in error_msg.lower():
            show_error(
                "Groq API rate limit exceeded.\n\n"
                "  Please wait a moment and try again."
            )
        elif "connect" in error_msg.lower() or "network" in error_msg.lower():
            show_error(
                "Unable to connect to Groq API.\n\n"
                "  Please check your internet connection."
            )
        else:
            show_error(f"An unexpected error occurred: {error_msg}")


def _view_last() -> None:
    """Display the last generated questions."""
    if _last_generated is None:
        show_info("No questions have been generated yet.")
        return

    formatted = format_questions(_last_generated)
    print(formatted)


def _save_flow() -> None:
    """Handle saving the last generated questions."""
    if _last_generated is None:
        show_info("No questions to save. Generate questions first.")
        return

    save_choice = get_save_choice()
    _handle_save(save_choice, _last_generated)


def _handle_save(choice: int, data: dict) -> None:
    """Process the save choice.

    Args:
        choice: 1=TXT, 2=JSON, 3=Don't Save.
        data: The question data to save.
    """
    try:
        if choice == 1:
            filepath = save_as_txt(data)
            show_success(f"Questions saved to: {filepath}")
        elif choice == 2:
            filepath = save_as_json(data)
            show_success(f"Questions saved to: {filepath}")
        elif choice == 3:
            show_info("Questions not saved.")
    except OSError as e:
        show_error(f"Failed to save file: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        show_goodbye()
        sys.exit(0)
