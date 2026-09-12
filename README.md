# AI Question Generator

An intelligent, terminal-based Python CLI application that generates educational questions and answers using the **Groq AI API**. Supports Multiple Choice Questions (MCQs), short-answer questions, and mixed question sets with configurable difficulty levels.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
  - [1. Prerequisites](#1-prerequisites)
  - [2. Clone the Repository](#2-clone-the-repository)
  - [3. Set Up Virtual Environment](#3-set-up-virtual-environment)
  - [4. Install Dependencies](#4-install-dependencies)
- [Environment Configuration](#environment-configuration)
  - [Obtaining a Groq API Key](#obtaining-a-groq-api-key)
  - [Creating the .env File](#creating-the-env-file)
  - [Configurable AI Models](#configurable-ai-models)
- [How to Run the Application](#how-to-run-the-application)
- [Terminal User Guide & Interactive Menu](#terminal-user-guide--interactive-menu)
- [Generated Question Formats](#generated-question-formats)
  - [MCQ JSON Schema](#mcq-json-schema)
  - [Short Question JSON Schema](#short-question-json-schema)
- [Saving Generated Questions](#saving-generated-questions)
- [Deployment & Distribution](DEPLOYMENT.md)
- [Testing](#testing)
- [Error Handling](#error-handling)
- [Security & Best Practices](#security--best-practices)
- [Future Improvements](#future-improvements)
- [License](#license)

---

## Overview

The **AI Question Generator** is a terminal-only Python tool engineered for students, educators, and content creators. Powered by Groq's high-speed inference engine, it generates tailored educational questions, multiple-choice options, answers, and detailed explanations on any given topic.

---

## Features

- **MCQ Generation** — Generate multiple-choice questions with 4 distinct options (A, B, C, D), designated correct answers, and thorough explanations.
- **Short-Answer Generation** — Produce concise conceptual questions with accurate answers and helpful context.
- **Mixed Mode** — Dynamically generate balanced sets containing both MCQs and short-answer questions (60/40 ratio).
- **Difficulty Selection** — Choose between `Easy`, `Medium`, and `Hard` complexity levels.
- **Configurable Count** — Generate anywhere from **1 to 50** questions in a single request.
- **Input Validation** — Robust terminal input loops that reject empty inputs, out-of-bounds numbers, and non-numeric inputs without crashing.
- **AI Output Validation** — Validates JSON schema integrity, option counts, answer key validity, and detects duplicate questions.
- **Automatic Retries** — Up to 3 automatic retry attempts when LLM response parsing or validation fails.
- **File Export** — Save generated questions directly to disk in timestamped `.txt` or `.json` formats.
- **Session History** — View previously generated questions within the current application session.
- **Professional Terminal UI** — Styled ANSI colors, progress spinner, clean tables, and cross-platform terminal compatibility.

---

## Technology Stack

- **Python 3.11+**
- **Groq Python SDK** (`groq`) — High-speed LLM inference
- **python-dotenv** — Secure environment variable loading from `.env`
- **pytest** — Unit testing suite with API mocking

---

## Project Structure

```text
AI-Question-Generator/
│
├── app.py                  # Main interactive CLI application entry point
├── config.py               # Application settings, constants, and .env loading
├── groq_client.py          # Wrapper for Groq SDK with custom error handling
├── question_generator.py   # Orchestrates generation, validation, and retry logic
├── prompt_templates.py     # Prompt engineering templates for MCQ, Short, and Mixed
├── formatter.py            # Terminal display and plain-text file formatting
├── validator.py            # JSON extraction, schema validation, and duplicate detection
│
├── utils/                  # Helper utilities package
│   ├── __init__.py
│   ├── input_handler.py    # Terminal user input validation loops
│   ├── terminal_ui.py      # Banners, menus, progress indicators, ANSI colors
│   └── file_handler.py     # Exports output to timestamped .txt and .json files
│
├── output/                 # Destination directory for saved output files
│   └── .gitkeep
│
├── tests/                  # Pytest automated test suite
│   ├── __init__.py
│   ├── test_generator.py   # Generator unit tests (Groq API mocked)
│   ├── test_validator.py   # Validator & JSON extraction tests
│   └── test_formatter.py   # Output formatter tests
│
├── .env                    # Environment file storing secret API key (gitignored)
├── .env.example            # Template for environment configuration
├── .gitignore              # Git ignore file
├── requirements.txt        # Project dependencies
├── README.md               # Complete project documentation
└── LICENSE                 # MIT License file
```

---

## Installation & Setup

### 1. Prerequisites

- Python 3.11 or higher installed (`python --version` or `python3 --version`).
- Git installed on your system.

### 2. Clone the Repository

Open your terminal or command prompt and clone the project:

```bash
git clone <repository-url>
cd AI-Question-Generator
```

### 3. Set Up Virtual Environment

It is recommended to use an isolated Python virtual environment:

#### Windows (PowerShell / Command Prompt):
```powershell
python -m venv venv
.\venv\Scripts\activate
```

#### macOS / Linux (Terminal):
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

### Obtaining a Groq API Key

1. Visit the Groq Console at [https://console.groq.com](https://console.groq.com).
2. Sign in or create a free account.
3. Navigate to **API Keys** and generate a new API key.

### Creating the `.env` File

In the root directory of the project, create a `.env` file (or copy `.env.example`):

```bash
# On Windows PowerShell
Copy-Item .env.example .env

# On macOS / Linux
cp .env.example .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> **Security Note:** The `.env` file is excluded from Git version control via `.gitignore`. Never commit API keys to version control.

### Configurable AI Models

By default, the application uses `openai/gpt-oss-120b`. You can override the model by setting `GROQ_MODEL` in your `.env` file:

```env
GROQ_MODEL=openai/gpt-oss-120b
```

Other compatible models on Groq include:
- `qwen/qwen3.8-27b`
- `groq/compound`

---

## How to Run the Application

### Terminal Quick Start (One-Liner Execution)

#### Windows (PowerShell / Command Prompt):
```powershell
cd D:\MyProject\AI-Question-Generator; python app.py
```

#### macOS / Linux:
```bash
cd AI-Question-Generator && python3 app.py
```

### Standard Execution Flow

1. Activate your virtual environment (if configured):
   ```bash
   # Windows PowerShell
   .\venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

2. Run the main CLI entry point:
   ```bash
   python app.py
   ```

---

## Terminal User Guide & Interactive Menu

When you launch the application, you will be presented with the main interactive menu:

```text
+================================================+
|          AI QUESTION GENERATOR                 |
|              Powered by Groq AI                |
+================================================+

  MAIN MENU
  ----------------------------------------
  1. Generate MCQs
  2. Generate Short Questions
  3. Generate Mixed Questions
  4. View Last Generated Questions
  5. Save Questions
  6. Exit
  ----------------------------------------

  Select option: 
```

### Step-by-Step Prompt Flow:

1. **Select Question Type (Options 1–3):**
   - Option `1`: Multiple Choice Questions (MCQs).
   - Option `2`: Short-answer conceptual questions.
   - Option `3`: Mixed format (MCQs + Short answer).

2. **Enter Topic:**
   - Type any educational subject (e.g., `Data Structures`, `Quantum Mechanics`, `World War II`).

3. **Select Difficulty:**
   - Option `1`: Easy
   - Option `2`: Medium
   - Option `3`: Hard

4. **Enter Number of Questions:**
   - Enter a value between **1** and **50**.

5. **Review Output:**
   - The application displays formatted questions, options, correct answers, and explanations.

6. **Save Results:**
   - Select `1` to export as `.txt`.
   - Select `2` to export as `.json`.
   - Select `3` to skip saving.

7. **View History / Save Later:**
   - Select `4` from the main menu to view the last generated batch.
   - Select `5` from the main menu to save the active batch.

8. **Exit:**
   - Select `6` or press `Ctrl+C` to cleanly exit the application.

---

## Generated Question Formats

### MCQ JSON Schema

```json
{
  "topic": "Data Structures",
  "difficulty": "Medium",
  "questions": [
    {
      "type": "mcq",
      "question": "Which data structure follows the LIFO principle?",
      "options": {
        "A": "Queue",
        "B": "Stack",
        "C": "Binary Tree",
        "D": "Linked List"
      },
      "answer": "B",
      "explanation": "A Stack follows the Last-In-First-Out (LIFO) order of operations."
    }
  ]
}
```

### Short Question JSON Schema

```json
{
  "topic": "Operating Systems",
  "difficulty": "Hard",
  "questions": [
    {
      "type": "short",
      "question": "Explain the concept of deadlock in operating systems.",
      "answer": "A deadlock occurs when two or more processes are unable to proceed because each is waiting for the other to release a resource.",
      "explanation": "Deadlock requires four simultaneous conditions: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait."
    }
  ]
}
```

---

## Saving Generated Questions

All exported files are written to the `output/` directory with unique ISO timestamp filenames:

```text
output/
├── questions_2026-09-04_22-18-59.txt
└── questions_2026-09-04_22-18-59.json
```

Existing files are never accidentally overwritten.

---

## Testing

The project includes an extensive test suite built with `pytest`. All tests mock external Groq API calls, allowing them to run offline without requiring an API key.

### Run All Unit Tests

```bash
pytest
```

### Run Tests in Verbose Mode

```bash
pytest -v
```

### Test Suite Overview (55 Tests Passed)

| Module | Test Coverage |
| :--- | :--- |
| `tests/test_generator.py` | MCQ, Short, and Mixed generation logic; retry system on malformed output; API error propagation |
| `tests/test_validator.py` | Markdown JSON extraction; MCQ option checks; answer key validation; duplicate detection |
| `tests/test_formatter.py` | MCQ/Short terminal formatting; plain text export formatting; missing key edge cases |

---

## Error Handling

The application is built defensively and handles failures cleanly without stack traces:

| Scenario | Handling & User Feedback |
| :--- | :--- |
| **Missing API Key** | Displays clear error instructions on how to create `.env` and exit gracefully. |
| **Invalid API Key** | Displays an authentication error message advising the user to check `.env`. |
| **Network Interruption** | Displays a connection error notice prompting the user to check internet connectivity. |
| **Rate Limit Exceeded** | Informs the user of rate limiting and prompts to wait before retrying. |
| **Malformed LLM JSON** | Automatically attempts regex extraction and retries generation up to 3 times. |
| **Invalid Terminal Input** | Catches non-numeric or out-of-range input and re-prompts the user cleanly. |
| **Windows Unicode Printing** | Configures stdout to UTF-8 to prevent `charmap` encoding errors. |

---

## Security Check & Best Practices

The **AI Question Generator** application adheres to industry-standard security practices for Python application development, environment management, and API integration.

### Security Audit Checklist

| Security Check | Status | Verification Mechanism |
| :--- | :---: | :--- |
| **No Hardcoded API Keys** | ✅ PASSED | Secrets loaded exclusively via `python-dotenv` from local `.env` |
| **Git Leakage Prevention** | ✅ PASSED | `.env` explicitly listed in `.gitignore`; `.env.example` provided as template |
| **No Unsafe Execution (`eval`)** | ✅ PASSED | All AI JSON responses parsed strictly via `json.loads()` and safe regex extraction |
| **Zero Code Injection Surface** | ✅ PASSED | User terminal inputs validated with type casts and strict range constraints |
| **Offline Test Isolation** | ✅ PASSED | Pytest suite uses `unittest.mock` to prevent external network or API key calls |
| **Exception Sanitization** | ✅ PASSED | Internal stack traces masked from end users; friendly error notices displayed |
| **Terminal Output Encoding Safety** | ✅ PASSED | `sys.stdout` reconfigured to UTF-8 to prevent `charmap` Unicode buffer crashes |

---

### Detailed Security Measures

1. **Secret & Credential Isolation:**
   - The application expects `GROQ_API_KEY` to be passed as an environment variable or loaded from an uncommitted `.env` file in the project root.
   - Source code files (`config.py`, `groq_client.py`, `app.py`) contain zero hardcoded credentials or fallback tokens.
   - `.gitignore` ensures `.env`, Python bytecode (`__pycache__`), virtual environments (`venv/`), and user output data (`output/*.txt`, `output/*.json`) are never tracked in Git.

2. **Safe Data Parsing:**
   - Response validation (`validator.py`) uses strict schema enforcement.
   - Response parsing uses `re` and standard `json.loads()`. Unsafe Python code evaluation mechanisms (`eval()`, `exec()`, `pickle.loads()`) are not used anywhere in the codebase.

3. **Input Validation & Crash Prevention:**
   - Input functions (`utils/input_handler.py`) enforce non-empty strings, integer conversions, and integer bounds (`1 <= count <= 50`).
   - Invalid user inputs trigger helpful guidance messages and retry loops without breaking program execution.

4. **Hermetic Testing:**
   - All unit tests in `tests/` patch the `GroqClient` using `unittest.mock.patch`.
   - Running `pytest` requires zero external network calls or API credentials.

---

## Future Improvements

- PDF export option for printing worksheets.
- Interactive terminal Quiz Mode with instant scoring.
- Category tagging and question bank search.
- Multi-language question generation.

---

## License

Distributed under the **MIT License**. See `LICENSE` for full details.
