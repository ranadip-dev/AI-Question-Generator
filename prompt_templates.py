"""
Prompt templates for AI question generation.

Provides structured prompts for MCQ, short-answer,
and mixed question generation.
"""


def get_mcq_prompt(topic: str, difficulty: str, count: int) -> str:
    """Build a prompt for generating multiple-choice questions.

    Args:
        topic: The subject topic.
        difficulty: Easy, Medium, or Hard.
        count: Number of questions to generate.

    Returns:
        A formatted prompt string.
    """
    return f"""Generate exactly {count} multiple-choice questions about "{topic}".

Difficulty: {difficulty}

Requirements:
1. Each question must be relevant to the topic "{topic}".
2. Each question must have exactly 4 options labeled A, B, C, D.
3. Exactly one option must be the correct answer.
4. Provide a clear explanation for the correct answer.
5. Difficulty should match "{difficulty}" level.
6. Do NOT generate duplicate questions.
7. Questions should test understanding, not just memorization.

Return ONLY valid JSON in this exact format (no markdown, no code fences, no extra text):

{{
  "topic": "{topic}",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "type": "mcq",
      "question": "Your question here?",
      "options": {{
        "A": "Option A text",
        "B": "Option B text",
        "C": "Option C text",
        "D": "Option D text"
      }},
      "answer": "A",
      "explanation": "Explanation of why A is correct."
    }}
  ]
}}

Generate exactly {count} questions. Return ONLY the JSON."""


def get_short_prompt(topic: str, difficulty: str, count: int) -> str:
    """Build a prompt for generating short-answer questions.

    Args:
        topic: The subject topic.
        difficulty: Easy, Medium, or Hard.
        count: Number of questions to generate.

    Returns:
        A formatted prompt string.
    """
    return f"""Generate exactly {count} short-answer questions about "{topic}".

Difficulty: {difficulty}

Requirements:
1. Each question must be relevant to the topic "{topic}".
2. Provide a clear and concise answer for each question.
3. Provide a brief explanation where useful.
4. Difficulty should match "{difficulty}" level.
5. Do NOT generate duplicate questions.
6. Answers should be informative but concise (2-4 sentences).

Return ONLY valid JSON in this exact format (no markdown, no code fences, no extra text):

{{
  "topic": "{topic}",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "type": "short",
      "question": "Your question here?",
      "answer": "Your concise answer here.",
      "explanation": "Additional explanation if useful."
    }}
  ]
}}

Generate exactly {count} questions. Return ONLY the JSON."""


def get_mixed_prompt(topic: str, difficulty: str, count: int) -> str:
    """Build a prompt for generating a mix of MCQ and short-answer questions.

    Args:
        topic: The subject topic.
        difficulty: Easy, Medium, or Hard.
        count: Number of questions to generate.

    Returns:
        A formatted prompt string.
    """
    mcq_count = round(count * 0.6)
    short_count = count - mcq_count

    return f"""Generate exactly {count} questions about "{topic}":
- {mcq_count} multiple-choice questions (MCQs)
- {short_count} short-answer questions

Difficulty: {difficulty}

Requirements:
1. All questions must be relevant to the topic "{topic}".
2. Each MCQ must have exactly 4 options labeled A, B, C, D with one correct answer.
3. Each short-answer question must have a clear, concise answer.
4. Provide explanations for all questions.
5. Difficulty should match "{difficulty}" level.
6. Do NOT generate duplicate questions.

Return ONLY valid JSON in this exact format (no markdown, no code fences, no extra text):

{{
  "topic": "{topic}",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "type": "mcq",
      "question": "MCQ question here?",
      "options": {{
        "A": "Option A",
        "B": "Option B",
        "C": "Option C",
        "D": "Option D"
      }},
      "answer": "A",
      "explanation": "Explanation here."
    }},
    {{
      "type": "short",
      "question": "Short question here?",
      "answer": "Answer here.",
      "explanation": "Explanation here."
    }}
  ]
}}

Generate exactly {count} questions total ({mcq_count} MCQs and {short_count} short-answer). Return ONLY the JSON."""
