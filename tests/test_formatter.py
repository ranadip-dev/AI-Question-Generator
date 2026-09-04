"""
Tests for the formatter module.

Tests terminal formatting of MCQ, short, and edge-case questions.
No real API key required.
"""

import pytest

from formatter import format_questions, format_mcq, format_short, format_questions_as_text


# --- Sample Data ---

SAMPLE_MCQ = {
    "type": "mcq",
    "question": "What is the capital of France?",
    "options": {
        "A": "London",
        "B": "Paris",
        "C": "Berlin",
        "D": "Madrid",
    },
    "answer": "B",
    "explanation": "Paris is the capital city of France.",
}

SAMPLE_SHORT = {
    "type": "short",
    "question": "What is photosynthesis?",
    "answer": "Photosynthesis is the process by which plants convert sunlight into energy.",
    "explanation": "It occurs in the chloroplasts of plant cells.",
}

SAMPLE_DATA = {
    "topic": "General Knowledge",
    "difficulty": "Easy",
    "questions": [SAMPLE_MCQ, SAMPLE_SHORT],
}


# --- MCQ Formatting Tests ---

class TestFormatMCQ:
    """Tests for MCQ formatting."""

    def test_mcq_contains_question(self):
        result = format_mcq(SAMPLE_MCQ, 1)
        assert "What is the capital of France?" in result

    def test_mcq_contains_all_options(self):
        result = format_mcq(SAMPLE_MCQ, 1)
        assert "A. London" in result
        assert "B. Paris" in result
        assert "C. Berlin" in result
        assert "D. Madrid" in result

    def test_mcq_contains_correct_answer(self):
        result = format_mcq(SAMPLE_MCQ, 1)
        assert "Correct Answer: B. Paris" in result

    def test_mcq_contains_explanation(self):
        result = format_mcq(SAMPLE_MCQ, 1)
        assert "Paris is the capital city of France." in result

    def test_mcq_contains_question_number(self):
        result = format_mcq(SAMPLE_MCQ, 5)
        assert "QUESTION 5" in result

    def test_mcq_contains_type_label(self):
        result = format_mcq(SAMPLE_MCQ, 1)
        assert "MCQ" in result


# --- Short Question Formatting Tests ---

class TestFormatShort:
    """Tests for short question formatting."""

    def test_short_contains_question(self):
        result = format_short(SAMPLE_SHORT, 1)
        assert "What is photosynthesis?" in result

    def test_short_contains_answer(self):
        result = format_short(SAMPLE_SHORT, 1)
        assert "Photosynthesis is the process" in result

    def test_short_contains_explanation(self):
        result = format_short(SAMPLE_SHORT, 1)
        assert "chloroplasts" in result

    def test_short_contains_question_number(self):
        result = format_short(SAMPLE_SHORT, 3)
        assert "QUESTION 3" in result

    def test_short_contains_type_label(self):
        result = format_short(SAMPLE_SHORT, 1)
        assert "Short Answer" in result


# --- Full Format Tests ---

class TestFormatQuestions:
    """Tests for the full format_questions function."""

    def test_format_all_questions(self):
        result = format_questions(SAMPLE_DATA)
        assert "General Knowledge" in result
        assert "Easy" in result
        assert "What is the capital of France?" in result
        assert "What is photosynthesis?" in result

    def test_format_shows_total_count(self):
        result = format_questions(SAMPLE_DATA)
        assert "2" in result

    def test_format_empty_data(self):
        result = format_questions({})
        assert "No questions to display" in result

    def test_format_none_data(self):
        result = format_questions(None)
        assert "No questions to display" in result

    def test_format_empty_questions_list(self):
        data = {"topic": "Test", "difficulty": "Easy", "questions": []}
        result = format_questions(data)
        assert "No questions to display" in result


# --- Text Export Formatting Tests ---

class TestFormatQuestionsAsText:
    """Tests for the text file export formatter."""

    def test_text_contains_header(self):
        result = format_questions_as_text(SAMPLE_DATA)
        assert "AI QUESTION GENERATOR" in result

    def test_text_contains_topic(self):
        result = format_questions_as_text(SAMPLE_DATA)
        assert "General Knowledge" in result

    def test_text_contains_questions(self):
        result = format_questions_as_text(SAMPLE_DATA)
        assert "What is the capital of France?" in result
        assert "What is photosynthesis?" in result

    def test_text_empty_data(self):
        result = format_questions_as_text({})
        assert "No questions available" in result


# --- Edge Cases ---

class TestEdgeCases:
    """Tests for edge case handling."""

    def test_mcq_missing_options_key(self):
        q = {
            "type": "mcq",
            "question": "Test?",
            "answer": "A",
            "explanation": "Test.",
        }
        result = format_mcq(q, 1)
        assert "Test?" in result
        # Should not crash even without options

    def test_short_missing_explanation(self):
        q = {
            "type": "short",
            "question": "Test?",
            "answer": "Answer here.",
        }
        result = format_short(q, 1)
        assert "Answer here." in result
        assert "Explanation" not in result

    def test_mcq_empty_explanation(self):
        q = {
            "type": "mcq",
            "question": "Test?",
            "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
            "answer": "A",
            "explanation": "",
        }
        result = format_mcq(q, 1)
        assert "Test?" in result
        # Empty explanation should not appear
        assert "Explanation:" not in result
