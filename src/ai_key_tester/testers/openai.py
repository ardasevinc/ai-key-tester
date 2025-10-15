"""OpenAI API key tester."""

from openai import OpenAI, APIError, AuthenticationError, RateLimitError, APIConnectionError

from .base import ProviderTester, TestResult


class OpenAITester(ProviderTester):
    """Tester for OpenAI API keys."""

    MODELS = [
        "gpt-5-mini",
        "gpt-4o",
        "gpt-4o-mini",
        "gpt-3.5-turbo",
    ]

    TEST_PROMPT = "Say 'Hello, World!' to confirm you're working."

    def __init__(self):
        """Initialize the OpenAI tester."""
        self.client: OpenAI | None = None

    def get_available_models(self) -> list[str]:
        """Get list of available OpenAI models."""
        return self.MODELS

    def get_default_model(self) -> str:
        """Get the default model for testing."""
        return "gpt-5-mini"

    def test_key(self, api_key: str, model: str | None = None) -> TestResult:
        """Test an OpenAI API key.

        Args:
            api_key: The OpenAI API key to test
            model: Optional model to use (defaults to gpt-5-mini)

        Returns:
            TestResult with success status and details
        """
        if model is None:
            model = self.get_default_model()

        # Create client with the provided key
        self.client = OpenAI(api_key=api_key)

        try:
            # Make a minimal test request
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": self.TEST_PROMPT}
                ],
                max_tokens=20,
                temperature=0.7,
            )

            # Extract response details
            content = response.choices[0].message.content or ""
            tokens_used = response.usage.total_tokens if response.usage else 0

            return TestResult(
                success=True,
                message="Success! Your OpenAI key is valid.",
                details={
                    "Model": model,
                    "Response": content,
                    "Tokens": str(tokens_used),
                }
            )

        except AuthenticationError as e:
            return TestResult(
                success=False,
                message="Invalid API key.",
                error_type="Authentication Error",
                suggestion="Check your key and try again. Make sure you copied it correctly.",
            )

        except RateLimitError as e:
            return TestResult(
                success=False,
                message="Rate limit exceeded.",
                error_type="Rate Limit Error",
                suggestion="Your key works but quota is exhausted. Try again later or upgrade your plan.",
            )

        except APIConnectionError as e:
            return TestResult(
                success=False,
                message=f"Network error: {str(e)}",
                error_type="Connection Error",
                suggestion="Check your internet connection and try again.",
            )

        except APIError as e:
            # Handle model not found and other API errors
            error_message = str(e)

            if "model" in error_message.lower() and "not found" in error_message.lower():
                return TestResult(
                    success=False,
                    message=f"Model '{model}' not found.",
                    error_type="Model Error",
                    suggestion=f"Your key might not have access to {model}. Try a different model.",
                )

            return TestResult(
                success=False,
                message=f"API error: {error_message}",
                error_type="API Error",
                suggestion="Check the error message above for details.",
            )

        except Exception as e:
            return TestResult(
                success=False,
                message=f"Unexpected error: {str(e)}",
                error_type="Unknown Error",
                suggestion="This is unexpected. Please try again or report the issue.",
            )
