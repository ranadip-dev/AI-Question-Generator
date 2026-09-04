"""
File handler module.

Saves generated questions to .txt and .json files
with timestamped filenames.
"""

import json
import os
from datetime import datetime

from formatter import format_questions_as_text
import config


def save_as_txt(data: dict, output_dir: str | None = None) -> str:
    """Save questions as a formatted .txt file.

    Args:
        data: The question data dictionary.
        output_dir: The output directory (defaults to config.OUTPUT_DIR).

    Returns:
        The path to the saved file.

    Raises:
        OSError: If the file cannot be written.
    """
    output_dir = output_dir or config.OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)

    filename = _generate_filename("txt")
    filepath = os.path.join(output_dir, filename)

    content = format_questions_as_text(data)

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return filepath
    except OSError as e:
        raise OSError(f"Failed to save file: {e}")


def save_as_json(data: dict, output_dir: str | None = None) -> str:
    """Save questions as a .json file.

    Args:
        data: The question data dictionary.
        output_dir: The output directory (defaults to config.OUTPUT_DIR).

    Returns:
        The path to the saved file.

    Raises:
        OSError: If the file cannot be written.
    """
    output_dir = output_dir or config.OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)

    filename = _generate_filename("json")
    filepath = os.path.join(output_dir, filename)

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return filepath
    except OSError as e:
        raise OSError(f"Failed to save file: {e}")


def _generate_filename(extension: str) -> str:
    """Generate a unique timestamped filename.

    Args:
        extension: The file extension (without dot).

    Returns:
        A filename string like 'questions_2026-09-04_21-30-15.txt'.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return f"questions_{timestamp}.{extension}"
