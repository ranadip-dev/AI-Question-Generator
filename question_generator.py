"""
Question generator module.

Orchestrates the question generation process by building prompts,
calling the Groq API, parsing responses, and validating output.
"""

from collections.abc import Callable

from groq_client import GroqClient
import prompt_templates
from validator import extract_json, validate_response
import config


class QuestionGenerator:
    """Generates educational questions using the Groq API."""

    def __init__(self) -> None:
        """Initialize the question generator with a Groq client."""
        self._client = GroqClient()

    def generate_questions(
        self,
        topic: str,
        question_type: str,
        difficulty: str,
        count: int,
        on_status: Callable[[str], None] | None = None,
    ) -> dict:
        """Generate questions with retry logic.

        Args:
            topic: The subject topic.
            question_type: 'mcq', 'short', or 'mixed'.
            difficulty: 'Easy', 'Medium', or 'Hard'.
            count: Number of questions to generate.
            on_status: Optional callback for status messages.

        Returns:
            Validated question data dictionary.

        Raises:
            RuntimeError: If generation fails after all retries.
        """
        prompt = self._build_prompt(topic, question_type, difficulty, count)
        last_error = ""

        for attempt in range(1, config.MAX_RETRIES + 1):
            try:
                if on_status:
                    on_status(f"Attempt {attempt}/{config.MAX_RETRIES}...")

                raw_response = self._client.generate_response(prompt)
                data = extract_json(raw_response)

                is_valid, errors = validate_response(data, question_type, count)

                if is_valid:
                    return data

                # If only the count is off but we got questions, use them
                if errors and all("Expected" in e and "questions" in e for e in errors):
                    if data.get("questions"):
                        return data

                last_error = "; ".join(errors)
                if on_status:
                    on_status(
                        f"Validation issues on attempt {attempt}: {last_error}"
                    )

            except ValueError as e:
                last_error = str(e)
                if on_status:
                    on_status(f"Attempt {attempt} failed: {last_error}")
            except Exception as e:
                last_error = str(e)
                raise  # Re-raise API errors (auth, rate-limit, network)

        raise RuntimeError(
            f"Failed to generate valid questions after {config.MAX_RETRIES} attempts.\n"
            f"Last error: {last_error}\n\n"
            "Please try again or check your API key and internet connection."
        )

    def _build_prompt(
        self, topic: str, question_type: str, difficulty: str, count: int
    ) -> str:
        """Build the appropriate prompt template.

        Args:
            topic: The subject topic.
            question_type: 'mcq', 'short', or 'mixed'.
            difficulty: Difficulty level.
            count: Number of questions.

        Returns:
            The formatted prompt string.
        """
        if question_type == "mcq":
            return prompt_templates.get_mcq_prompt(topic, difficulty, count)
        elif question_type == "short":
            return prompt_templates.get_short_prompt(topic, difficulty, count)
        elif question_type == "mixed":
            return prompt_templates.get_mixed_prompt(topic, difficulty, count)
        else:
            raise ValueError(f"Unknown question type: {question_type}")
