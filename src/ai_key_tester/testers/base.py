"""Base class for API key testers."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class TestResult:
    """Result of a key test operation."""

    success: bool
    message: str
    details: dict[str, str] | None = None
    error_type: str | None = None
    suggestion: str | None = None


class ProviderTester(ABC):
    """Abstract base class for provider key testers."""

    @abstractmethod
    def test_key(self, api_key: str, model: str | None = None) -> TestResult:
        """Test an API key with a simple request.

        Args:
            api_key: The API key to test
            model: Optional model to use for testing

        Returns:
            TestResult with success status and details
        """
        pass

    @abstractmethod
    def get_available_models(self) -> list[str]:
        """Get list of available models for this provider.

        Returns:
            List of model identifiers
        """
        pass

    @abstractmethod
    def get_default_model(self) -> str:
        """Get the default model for testing.

        Returns:
            Default model identifier
        """
        pass
