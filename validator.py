"""
Validator module for AI-generated questions.

Validates the structure, content, and integrity of
questions returned by the AI model.
"""

import json
import re
from typing import Any


def extract_json(text: str) -> dict[str, Any]:
    """Extract and parse JSON from a text response.

    Handles cases where the AI wraps JSON in markdown code fences
    or adds extra text around the JSON.

    Args:
        text: Raw text that should contain JSON.

    Returns:
        Parsed dictionary.

    Raises:
        ValueError: If no valid JSON can be extracted.
    """
    if not text or not text.strip():
        raise ValueError("Empty response received.")

    cleaned = text.strip()

    # Try direct parse first
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Remove markdown code fences: ```json ... ``` or ``` ... ```
    fence_pattern = r"```(?:json)?\s*\n?(.*?)\n?\s*```"
    match = re.search(fence_pattern, cleaned, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            pass

    # Try to find a JSON object in the text
    brace_start = cleaned.find("{")
    brace_end = cleaned.rfind("}")
    if brace_start != -1 and brace_end != -1 and brace_end > brace_start:
        try:
            return json.loads(cleaned[brace_start : brace_end + 1])
        except json.JSONDecodeError:
            pass

    raise ValueError(
        "Could not extract valid JSON from the AI response. "
        "The response may be malformed."
    )


def validate_response(
    data: dict[str, Any],
    expected_type: str,
    expected_count: int,
) -> tuple[bool, list[str]]:
    """Validate the full question response structure.

    Args:
        data: Parsed question data dictionary.
        expected_type: 'mcq', 'short', or 'mixed'.
        expected_count: The number of questions requested.

    Returns:
        A tuple of (is_valid, list_of_error_messages).
    """
    errors: list[str] = []

    if not isinstance(data, dict):
        return False, ["Response is not a valid JSON object."]

    questions = data.get("questions")
    if not isinstance(questions, list):
        return False, ["Response does not contain a 'questions' list."]

    if len(questions) == 0:
        return False, ["No questions were generated."]

    if len(questions) != expected_count:
        errors.append(
            f"Expected {expected_count} questions, got {len(questions)}."
        )

    # Validate each question
    seen_texts: list[str] = []
    for i, q in enumerate(questions, start=1):
        q_errors = _validate_question(q, i, expected_type)
        errors.extend(q_errors)

        # Check for duplicates
        q_text = q.get("question", "").strip().lower()
        if q_text and q_text in seen_texts:
            errors.append(f"Q{i}: Duplicate question detected.")
        elif q_text:
            seen_texts.append(q_text)

    is_valid = len(errors) == 0
    return is_valid, errors


def _validate_question(
    q: dict[str, Any], index: int, expected_type: str
) -> list[str]:
    """Validate a single question entry.

    Args:
        q: A single question dictionary.
        index: The question number (for error messages).
        expected_type: The expected question type.

    Returns:
        A list of error messages (empty if valid).
    """
    errors: list[str] = []

    if not isinstance(q, dict):
        return [f"Q{index}: Not a valid question object."]

    q_type = q.get("type", "").lower()
    question_text = q.get("question", "").strip()

    if not question_text:
        errors.append(f"Q{index}: Question text is empty.")

    # For mixed, accept either mcq or short
    if expected_type == "mixed":
        if q_type not in ("mcq", "short"):
            errors.append(
                f"Q{index}: Invalid question type '{q_type}'. "
                "Expected 'mcq' or 'short'."
            )
    else:
        if q_type != expected_type:
            errors.append(
                f"Q{index}: Expected type '{expected_type}', got '{q_type}'."
            )

    # Type-specific validation
    if q_type == "mcq":
        errors.extend(_validate_mcq(q, index))
    elif q_type == "short":
        errors.extend(_validate_short(q, index))

    return errors


def _validate_mcq(q: dict[str, Any], index: int) -> list[str]:
    """Validate an MCQ question.

    Args:
        q: The MCQ question dictionary.
        index: The question number.

    Returns:
        A list of error messages.
    """
    errors: list[str] = []
    options = q.get("options")

    if not isinstance(options, dict):
        errors.append(f"Q{index}: MCQ is missing 'options'.")
        return errors

    expected_keys = {"A", "B", "C", "D"}
    actual_keys = set(options.keys())

    if actual_keys != expected_keys:
        if len(actual_keys) != 4:
            errors.append(
                f"Q{index}: MCQ must have exactly 4 options (A, B, C, D), "
                f"got {len(actual_keys)}."
            )
        else:
            errors.append(
                f"Q{index}: MCQ options must be labeled A, B, C, D. "
                f"Got: {sorted(actual_keys)}."
            )

    # Validate option values are non-empty
    for key in expected_keys & actual_keys:
        if not str(options.get(key, "")).strip():
            errors.append(f"Q{index}: Option {key} is empty.")

    answer = q.get("answer", "").strip().upper()
    if answer not in expected_keys:
        errors.append(
            f"Q{index}: Answer '{answer}' is not a valid option (A/B/C/D)."
        )

    if not q.get("explanation", "").strip():
        errors.append(f"Q{index}: Missing explanation.")

    return errors


def _validate_short(q: dict[str, Any], index: int) -> list[str]:
    """Validate a short-answer question.

    Args:
        q: The short question dictionary.
        index: The question number.

    Returns:
        A list of error messages.
    """
    errors: list[str] = []

    answer = q.get("answer", "").strip()
    if not answer:
        errors.append(f"Q{index}: Short question is missing an answer.")

    return errors
