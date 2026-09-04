"""
Tests for the validator module.

Tests JSON extraction, response validation, and edge cases.
No real API key required.
"""

import pytest

from validator import extract_json, validate_response


# --- JSON Extraction Tests ---

class TestExtractJson:
    """Tests for the extract_json function."""

    def test_extract_valid_json(self):
        text = '{"topic": "Python", "questions": []}'
        result = extract_json(text)
        assert result["topic"] == "Python"

    def test_extract_json_from_code_fence(self):
        text = '```json\n{"topic": "Python", "questions": []}\n```'
        result = extract_json(text)
        assert result["topic"] == "Python"

    def test_extract_json_from_plain_fence(self):
        text = '```\n{"topic": "Python", "questions": []}\n```'
        result = extract_json(text)
        assert result["topic"] == "Python"

    def test_extract_json_with_surrounding_text(self):
        text = 'Here is the result:\n{"topic": "Python", "questions": []}\nDone!'
        result = extract_json(text)
        assert result["topic"] == "Python"

    def test_extract_empty_string_raises(self):
        with pytest.raises(ValueError, match="Empty response"):
            extract_json("")

    def test_extract_whitespace_only_raises(self):
        with pytest.raises(ValueError, match="Empty response"):
            extract_json("   \n  ")

    def test_extract_no_json_raises(self):
        with pytest.raises(ValueError, match="Could not extract valid JSON"):
            extract_json("This is just plain text with no JSON.")

    def test_extract_invalid_json_raises(self):
        with pytest.raises(ValueError, match="Could not extract valid JSON"):
            extract_json("{invalid json content here}")


# --- MCQ Validation Tests ---

class TestValidateMCQ:
    """Tests for MCQ validation."""

    def test_valid_mcq(self):
        data = {
            "topic": "Python",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What is Python?",
                    "options": {
                        "A": "A snake",
                        "B": "A language",
                        "C": "A tool",
                        "D": "A framework",
                    },
                    "answer": "B",
                    "explanation": "Python is a programming language.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert is_valid
        assert errors == []

    def test_mcq_missing_options(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What?",
                    "answer": "A",
                    "explanation": "Because.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert not is_valid
        assert any("missing 'options'" in e.lower() for e in errors)

    def test_mcq_wrong_option_count(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What?",
                    "options": {"A": "One", "B": "Two"},
                    "answer": "A",
                    "explanation": "Because.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert not is_valid
        assert any("exactly 4 options" in e for e in errors)

    def test_mcq_invalid_answer_key(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What?",
                    "options": {
                        "A": "One",
                        "B": "Two",
                        "C": "Three",
                        "D": "Four",
                    },
                    "answer": "E",
                    "explanation": "Because.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert not is_valid
        assert any("not a valid option" in e for e in errors)

    def test_mcq_empty_question_text(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "",
                    "options": {
                        "A": "One",
                        "B": "Two",
                        "C": "Three",
                        "D": "Four",
                    },
                    "answer": "A",
                    "explanation": "Because.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert not is_valid
        assert any("empty" in e.lower() for e in errors)

    def test_mcq_missing_explanation(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What?",
                    "options": {
                        "A": "One",
                        "B": "Two",
                        "C": "Three",
                        "D": "Four",
                    },
                    "answer": "A",
                    "explanation": "",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mcq", 1)
        assert not is_valid
        assert any("explanation" in e.lower() for e in errors)


# --- Short Question Validation Tests ---

class TestValidateShort:
    """Tests for short question validation."""

    def test_valid_short_question(self):
        data = {
            "topic": "DBMS",
            "difficulty": "Medium",
            "questions": [
                {
                    "type": "short",
                    "question": "What is SQL?",
                    "answer": "Structured Query Language.",
                    "explanation": "Used for managing databases.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "short", 1)
        assert is_valid
        assert errors == []

    def test_short_missing_answer(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "short",
                    "question": "What?",
                    "answer": "",
                    "explanation": "",
                }
            ],
        }
        is_valid, errors = validate_response(data, "short", 1)
        assert not is_valid
        assert any("missing an answer" in e.lower() for e in errors)


# --- Mixed Validation Tests ---

class TestValidateMixed:
    """Tests for mixed question validation."""

    def test_valid_mixed_questions(self):
        data = {
            "topic": "OS",
            "difficulty": "Hard",
            "questions": [
                {
                    "type": "mcq",
                    "question": "What is a process?",
                    "options": {
                        "A": "A program",
                        "B": "A file",
                        "C": "An instance of a running program",
                        "D": "A thread",
                    },
                    "answer": "C",
                    "explanation": "A process is an instance of a running program.",
                },
                {
                    "type": "short",
                    "question": "What is paging?",
                    "answer": "Paging is a memory management scheme.",
                    "explanation": "It divides memory into fixed-size pages.",
                },
            ],
        }
        is_valid, errors = validate_response(data, "mixed", 2)
        assert is_valid
        assert errors == []

    def test_mixed_invalid_type(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "essay",
                    "question": "Discuss...",
                    "answer": "Long answer.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "mixed", 1)
        assert not is_valid
        assert any("invalid question type" in e.lower() for e in errors)


# --- Duplicate Detection Tests ---

class TestDuplicateDetection:
    """Tests for duplicate question detection."""

    def test_detects_duplicate_questions(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "short",
                    "question": "What is Python?",
                    "answer": "A programming language.",
                },
                {
                    "type": "short",
                    "question": "What is Python?",
                    "answer": "A scripting language.",
                },
            ],
        }
        is_valid, errors = validate_response(data, "short", 2)
        assert not is_valid
        assert any("duplicate" in e.lower() for e in errors)


# --- Count Validation Tests ---

class TestCountValidation:
    """Tests for question count validation."""

    def test_wrong_question_count(self):
        data = {
            "topic": "Test",
            "difficulty": "Easy",
            "questions": [
                {
                    "type": "short",
                    "question": "What?",
                    "answer": "Something.",
                }
            ],
        }
        is_valid, errors = validate_response(data, "short", 5)
        assert not is_valid
        assert any("expected 5" in e.lower() for e in errors)

    def test_empty_questions_list(self):
        data = {"topic": "Test", "difficulty": "Easy", "questions": []}
        is_valid, errors = validate_response(data, "short", 1)
        assert not is_valid
        assert any("no questions" in e.lower() for e in errors)

    def test_missing_questions_key(self):
        data = {"topic": "Test", "difficulty": "Easy"}
        is_valid, errors = validate_response(data, "short", 1)
        assert not is_valid

    def test_not_a_dict(self):
        is_valid, errors = validate_response("not a dict", "short", 1)
        assert not is_valid
