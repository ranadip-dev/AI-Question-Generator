"""
Groq API client module.

Handles all communication with the Groq API, including
client initialization, request sending, and error handling.
"""

from groq import Groq, APIError, AuthenticationError, RateLimitError, APIConnectionError
import config


class GroqClient:
    """Wrapper around the Groq SDK for generating AI responses."""

    def __init__(self) -> None:
        """Initialize the Groq client with the configured API key."""
        if not config.validate_api_key():
            raise ValueError(
                "GROQ_API_KEY is not configured.\n\n"
                "Please create a .env file and add:\n\n"
                "  GROQ_API_KEY=your_api_key_here\n"
            )
        self._client = Groq(api_key=config.GROQ_API_KEY)
        self._model = config.GROQ_MODEL

    def generate_response(self, prompt: str) -> str:
        """Send a prompt to the Groq API and return the text response.

        Args:
            prompt: The prompt string to send.

        Returns:
            The text content of the model's response.

        Raises:
            AuthenticationError: If the API key is invalid.
            RateLimitError: If the rate limit has been exceeded.
            APIConnectionError: If there is a network issue.
            APIError: For other Groq API errors.
            ValueError: If the response is empty.
        """
        try:
            chat_completion = self._client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an expert educational content creator. "
                            "You generate high-quality questions and answers. "
                            "Always respond with valid JSON only. "
                            "Do not include markdown, code fences, or extra text."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                model=self._model,
                temperature=0.7,
                max_tokens=4096,
            )

            content = chat_completion.choices[0].message.content
            if not content or not content.strip():
                raise ValueError("Received empty response from Groq API.")
            return content.strip()

        except AuthenticationError:
            raise
        except RateLimitError:
            raise
        except APIConnectionError:
            raise
        except APIError:
            raise
