"""
Formatter module for displaying questions in the terminal.

Provides formatted output for MCQ, short-answer, and mixed questions.
"""


def format_questions(data: dict) -> str:
    """Format all questions for terminal display.

    Args:
        data: The full question data dictionary.

    Returns:
        A formatted string ready for terminal printing.
    """
    if not data or "questions" not in data:
        return "No questions to display."

    questions = data.get("questions", [])
    if not questions:
        return "No questions to display."

    topic = data.get("topic", "Unknown")
    difficulty = data.get("difficulty", "Unknown")

    lines: list[str] = []
    lines.append("")
    lines.append(f"  Topic      : {topic}")
    lines.append(f"  Difficulty : {difficulty}")
    lines.append(f"  Total      : {len(questions)}")
    lines.append("")

    for i, q in enumerate(questions, start=1):
        q_type = q.get("type", "").lower()
        if q_type == "mcq":
            lines.append(format_mcq(q, i))
        elif q_type == "short":
            lines.append(format_short(q, i))
        else:
            lines.append(format_unknown(q, i))

    return "\n".join(lines)


def format_mcq(q: dict, index: int) -> str:
    """Format a single MCQ for terminal display.

    Args:
        q: The MCQ question dictionary.
        index: The question number.

    Returns:
        A formatted MCQ string.
    """
    lines: list[str] = []
    separator = "=" * 50

    lines.append(separator)
    lines.append(f"  QUESTION {index} (MCQ)")
    lines.append(separator)
    lines.append("")
    lines.append(f"  {q.get('question', 'N/A')}")
    lines.append("")

    options = q.get("options", {})
    for key in ["A", "B", "C", "D"]:
        option_text = options.get(key, "N/A")
        lines.append(f"    {key}. {option_text}")

    lines.append("")

    answer_key = q.get("answer", "?").strip().upper()
    answer_text = options.get(answer_key, "")
    lines.append(f"  Correct Answer: {answer_key}. {answer_text}")
    lines.append("")

    explanation = q.get("explanation", "").strip()
    if explanation:
        lines.append(f"  Explanation:")
        lines.append(f"  {explanation}")

    lines.append("")
    return "\n".join(lines)


def format_short(q: dict, index: int) -> str:
    """Format a single short-answer question for terminal display.

    Args:
        q: The short question dictionary.
        index: The question number.

    Returns:
        A formatted short question string.
    """
    lines: list[str] = []
    separator = "=" * 50

    lines.append(separator)
    lines.append(f"  QUESTION {index} (Short Answer)")
    lines.append(separator)
    lines.append("")
    lines.append(f"  {q.get('question', 'N/A')}")
    lines.append("")

    answer = q.get("answer", "N/A").strip()
    lines.append(f"  Answer:")
    lines.append(f"  {answer}")

    explanation = q.get("explanation", "").strip()
    if explanation:
        lines.append("")
        lines.append(f"  Explanation:")
        lines.append(f"  {explanation}")

    lines.append("")
    return "\n".join(lines)


def format_unknown(q: dict, index: int) -> str:
    """Format a question with an unknown type.

    Args:
        q: The question dictionary.
        index: The question number.

    Returns:
        A formatted string for the unknown question.
    """
    lines: list[str] = []
    separator = "=" * 50

    lines.append(separator)
    lines.append(f"  QUESTION {index} (Unknown Type)")
    lines.append(separator)
    lines.append("")
    lines.append(f"  {q.get('question', 'N/A')}")
    lines.append("")

    answer = q.get("answer", "").strip()
    if answer:
        lines.append(f"  Answer: {answer}")
        lines.append("")

    return "\n".join(lines)


def format_questions_as_text(data: dict) -> str:
    """Format questions as plain text suitable for saving to a .txt file.

    Args:
        data: The full question data dictionary.

    Returns:
        Plain text representation of all questions.
    """
    if not data or "questions" not in data:
        return "No questions available."

    questions = data.get("questions", [])
    topic = data.get("topic", "Unknown")
    difficulty = data.get("difficulty", "Unknown")

    lines: list[str] = []
    lines.append("AI QUESTION GENERATOR — Generated Questions")
    lines.append("=" * 50)
    lines.append(f"Topic      : {topic}")
    lines.append(f"Difficulty : {difficulty}")
    lines.append(f"Total      : {len(questions)}")
    lines.append("=" * 50)
    lines.append("")

    for i, q in enumerate(questions, start=1):
        q_type = q.get("type", "").lower()

        lines.append(f"Q{i}. {q.get('question', 'N/A')}")

        if q_type == "mcq":
            options = q.get("options", {})
            for key in ["A", "B", "C", "D"]:
                lines.append(f"    {key}. {options.get(key, 'N/A')}")
            answer_key = q.get("answer", "?").strip().upper()
            answer_text = options.get(answer_key, "")
            lines.append(f"")
            lines.append(f"Correct Answer: {answer_key}. {answer_text}")
        elif q_type == "short":
            answer = q.get("answer", "N/A").strip()
            lines.append(f"")
            lines.append(f"Answer: {answer}")

        explanation = q.get("explanation", "").strip()
        if explanation:
            lines.append(f"Explanation: {explanation}")

        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    return "\n".join(lines)
