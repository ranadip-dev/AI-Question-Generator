"""
Terminal UI module.

Provides banners, menus, separators, and styled messages
for the terminal interface.
"""

import sys
import time
import threading


# --- Color Support ---

def _supports_color() -> bool:
    """Check if the terminal supports ANSI color codes."""
    if not hasattr(sys.stdout, "isatty"):
        return False
    if not sys.stdout.isatty():
        return False
    # Windows Terminal and modern consoles support ANSI
    try:
        import os
        if os.name == "nt":
            # Enable ANSI escape sequences on Windows 10+
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
            return True
    except Exception:
        pass
    return True


_COLOR_ENABLED = _supports_color()


def _colorize(text: str, code: str) -> str:
    """Apply ANSI color code to text if colors are supported."""
    if _COLOR_ENABLED:
        return f"\033[{code}m{text}\033[0m"
    return text


def green(text: str) -> str:
    """Apply green color."""
    return _colorize(text, "32")


def red(text: str) -> str:
    """Apply red color."""
    return _colorize(text, "31")


def yellow(text: str) -> str:
    """Apply yellow color."""
    return _colorize(text, "33")


def cyan(text: str) -> str:
    """Apply cyan color."""
    return _colorize(text, "36")


def bold(text: str) -> str:
    """Apply bold style."""
    return _colorize(text, "1")


# --- UI Components ---

def show_banner() -> None:
    """Display the application banner."""
    banner = """
+================================================+
|          AI QUESTION GENERATOR                 |
|              Powered by Groq AI                |
+================================================+
"""
    print(cyan(banner))


def show_menu() -> None:
    """Display the main menu."""
    print(bold("  MAIN MENU"))
    print("  " + "-" * 40)
    print("  1. Generate MCQs")
    print("  2. Generate Short Questions")
    print("  3. Generate Mixed Questions")
    print("  4. View Last Generated Questions")
    print("  5. Save Questions")
    print("  6. Exit")
    print("  " + "-" * 40)
    print()


def show_separator() -> None:
    """Display a separator line."""
    print("-" * 50)


def show_success(message: str) -> None:
    """Display a success message."""
    symbol = "+" if not _COLOR_ENABLED else "✓"
    print(green(f"\n  {symbol} {message}\n"))


def show_error(message: str) -> None:
    """Display an error message."""
    print(red(f"\n  [ERROR] {message}\n"))


def show_info(message: str) -> None:
    """Display an informational message."""
    print(yellow(f"\n  [INFO] {message}\n"))


def show_warning(message: str) -> None:
    """Display a warning message."""
    print(yellow(f"\n  [WARNING] {message}\n"))


class ProgressIndicator:
    """A simple animated progress indicator for the terminal."""

    def __init__(self, message: str = "Generating questions") -> None:
        self._message = message
        self._running = False
        self._thread: threading.Thread | None = None

    def start(self) -> None:
        """Start the progress indicator animation."""
        self._running = True
        self._thread = threading.Thread(target=self._animate, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """Stop the progress indicator animation."""
        self._running = False
        if self._thread:
            self._thread.join(timeout=2)
        # Clear the progress line
        sys.stdout.write("\r" + " " * 60 + "\r")
        sys.stdout.flush()

    def _animate(self) -> None:
        """Run the animation loop."""
        chars = "|/-\\"
        idx = 0
        while self._running:
            sys.stdout.write(f"\r  {chars[idx % len(chars)]} {self._message}...")
            sys.stdout.flush()
            idx += 1
            time.sleep(0.15)


def show_generation_summary(topic: str, difficulty: str, count: int) -> None:
    """Display a summary after successful question generation."""
    print(f"  Topic      : {topic}")
    print(f"  Difficulty : {difficulty}")
    print(f"  Total      : {count}")
    print()


def show_goodbye() -> None:
    """Display the exit message."""
    print()
    print(cyan("  Thank you for using AI Question Generator!"))
    print(cyan("  Goodbye."))
    print()
