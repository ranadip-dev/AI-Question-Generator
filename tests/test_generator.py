"""
Tests for the question generator module.

Uses mocked Groq API responses — no real API key required.
"""

import json
import pytest
from unittest.mock import patch, MagicMock

from question_generator import QuestionGenerator


# --- Sample API Responses ---

VALID_MCQ_RESPONSE = json.dumps({
    "topic": "Python",
    "difficulty": "Easy",
    "questions": [
        {
            "type": "mcq",
            "question": "What keyword is used to define a function in Python?",
            "options": {
                "A": "func",
                "B": "def",
                "C": "function",
                "D": "define",
            },
            "answer": "B",
            "explanation": "The 'def' keyword is used to define functions in Python.",
        },
        {
            "type": "mcq",
            "question": "Which data type is immutable in Python?",
            "options": {
                "A": "List",
                "B": "Dictionary",
                "C": "Tuple",
                "D": "Set",
            },
            "answer": "C",
            "explanation": "Tuples are immutable in Python.",
        },
    ],
})

VALID_SHORT_RESPONSE = json.dumps({
    "topic": "DBMS",
    "difficulty": "Medium",
    "questions": [
        {
            "type": "short",
            "question": "What is normalization in databases?",
            "answer": "Normalization is the process of organizing data to reduce redundancy.",
            "explanation": "It involves dividing large tables into smaller ones and defining relationships.",
        },
        {
            "type": "short",
            "question": "What is a primary key?",
            "answer": "A primary key is a unique identifier for each record in a table.",
            "explanation": "It ensures that no two rows have the same key value.",
        },
    ],
})

VALID_MIXED_RESPONSE = json.dumps({
    "topic": "Operating System",
    "difficulty": "Hard",
    "questions": [
        {
            "type": "mcq",
            "question": "Which scheduling algorithm is non-preemptive?",
            "options": {
                "A": "Round Robin",
                "B": "FCFS",
                "C": "SRTF",
                "D": "Priority Preemptive",
            },
            "answer": "B",
            "explanation": "FCFS (First Come First Served) is non-preemptive.",
        },
        {
            "type": "short",
            "question": "What is a deadlock?",
            "answer": "A deadlock is a situation where two or more processes are waiting for each other indefinitely.",
            "explanation": "It occurs when circular wait, mutual exclusion, hold and wait, and no preemption conditions are met.",
        },
    ],
})

INVALID_JSON_RESPONSE = "This is not valid JSON at all"

MALFORMED_MCQ_RESPONSE = json.dumps({
    "topic": "Test",
    "difficulty": "Easy",
    "questions": [
        {
            "type": "mcq",
            "question": "Bad question?",
            "options": {"A": "Only one option"},
            "answer": "Z",
            "explanation": "",
        },
    ],
})


# --- Fixtures ---

@pytest.fixture
def mock_generator():
    """Create a QuestionGenerator with a mocked Groq client."""
    with patch("question_generator.GroqClient") as MockClient:
        mock_instance = MagicMock()
        MockClient.return_value = mock_instance
        gen = QuestionGenerator()
        yield gen, mock_instance


# --- Tests ---

class TestMCQGeneration:
    """Tests for MCQ question generation."""

    def test_generate_valid_mcqs(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_MCQ_RESPONSE

        result = gen.generate_questions("Python", "mcq", "Easy", 2)

        assert result is not None
        assert result["topic"] == "Python"
        assert len(result["questions"]) == 2
        for q in result["questions"]:
            assert q["type"] == "mcq"
            assert "options" in q
            assert len(q["options"]) == 4
            assert q["answer"] in ("A", "B", "C", "D")

    def test_mcq_has_explanation(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_MCQ_RESPONSE

        result = gen.generate_questions("Python", "mcq", "Easy", 2)

        for q in result["questions"]:
            assert q.get("explanation")


class TestShortGeneration:
    """Tests for short-answer question generation."""

    def test_generate_valid_short_questions(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_SHORT_RESPONSE

        result = gen.generate_questions("DBMS", "short", "Medium", 2)

        assert result is not None
        assert result["topic"] == "DBMS"
        assert len(result["questions"]) == 2
        for q in result["questions"]:
            assert q["type"] == "short"
            assert q.get("answer")

    def test_short_has_question_text(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_SHORT_RESPONSE

        result = gen.generate_questions("DBMS", "short", "Medium", 2)

        for q in result["questions"]:
            assert q.get("question")


class TestMixedGeneration:
    """Tests for mixed question generation."""

    def test_generate_valid_mixed_questions(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_MIXED_RESPONSE

        result = gen.generate_questions("Operating System", "mixed", "Hard", 2)

        assert result is not None
        types = {q["type"] for q in result["questions"]}
        assert "mcq" in types
        assert "short" in types

    def test_mixed_total_count(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = VALID_MIXED_RESPONSE

        result = gen.generate_questions("Operating System", "mixed", "Hard", 2)

        assert len(result["questions"]) == 2


class TestRetryLogic:
    """Tests for retry behavior on failure."""

    def test_retries_on_invalid_json(self, mock_generator):
        gen, mock_client = mock_generator
        # Fail twice, succeed on third
        mock_client.generate_response.side_effect = [
            INVALID_JSON_RESPONSE,
            INVALID_JSON_RESPONSE,
            VALID_MCQ_RESPONSE,
        ]

        result = gen.generate_questions("Python", "mcq", "Easy", 2)
        assert result is not None
        assert mock_client.generate_response.call_count == 3

    def test_fails_after_max_retries(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.return_value = INVALID_JSON_RESPONSE

        with pytest.raises(RuntimeError, match="Failed to generate"):
            gen.generate_questions("Python", "mcq", "Easy", 2)

        assert mock_client.generate_response.call_count == 3


class TestAPIErrors:
    """Tests for API error handling."""

    def test_api_error_propagates(self, mock_generator):
        gen, mock_client = mock_generator
        mock_client.generate_response.side_effect = Exception("Connection refused")

        with pytest.raises(Exception, match="Connection refused"):
            gen.generate_questions("Python", "mcq", "Easy", 2)
