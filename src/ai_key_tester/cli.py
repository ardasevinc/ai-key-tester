"""CLI interface for AI Key Tester."""

import os
import sys
import questionary
from questionary import Style

from .testers import OpenAITester
from .utils import print_error, print_success, print_info, print_title

# Custom style for questionary prompts
STYLE = Style([
    ("qmark", "fg:#00d7ff bold"),         # question mark
    ("question", "fg:#ffffff bold"),       # question text
    ("answer", "fg:#00d7ff bold"),        # user's answer
    ("pointer", "fg:#00d7ff bold"),       # pointer for select
    ("highlighted", "fg:#00d7ff bold"),   # highlighted choice
    ("selected", "fg:#00d7ff"),           # selected choice
    ("separator", "fg:#555555"),          # separator
    ("instruction", "fg:#888888"),        # instructions
])


def test_openai_key() -> None:
    """Run the OpenAI key testing flow."""
    tester = OpenAITester()

    # Check for API key in environment
    env_key = os.getenv("OPENAI_API_KEY")
    if env_key:
        use_env = questionary.confirm(
            "Found OPENAI_API_KEY in environment. Use it?",
            default=True,
            style=STYLE,
        ).ask()

        if use_env:
            api_key = env_key
        else:
            api_key = questionary.password(
                "Enter your OpenAI API key:",
                style=STYLE,
            ).ask()
    else:
        api_key = questionary.password(
            "Enter your OpenAI API key:",
            style=STYLE,
        ).ask()

    # Handle cancellation
    if api_key is None:
        print_info("Cancelled.")
        return

    # Ask for model selection
    models = tester.get_available_models()
    default_model = tester.get_default_model()

    model = questionary.select(
        "Select model to test:",
        choices=models,
        default=default_model,
        style=STYLE,
    ).ask()

    # Handle cancellation
    if model is None:
        print_info("Cancelled.")
        return

    # Test the key
    print()
    print_info(f"Testing key with {model}...")
    print()

    result = tester.test_key(api_key, model)

    # Display results
    if result.success:
        print_success(result.message, result.details)
    else:
        print_error(result.message, result.suggestion)

    print()


def run_cli() -> None:
    """Main CLI entry point."""
    try:
        print_title()

        # Main menu loop
        while True:
            action = questionary.select(
                "What would you like to do?",
                choices=[
                    "Test OpenAI Key",
                    "Exit",
                ],
                style=STYLE,
            ).ask()

            # Handle cancellation (Ctrl+C)
            if action is None:
                print()
                print_info("Goodbye!")
                sys.exit(0)

            if action == "Test OpenAI Key":
                print()
                test_openai_key()

            elif action == "Exit":
                print()
                print_info("Goodbye!")
                break

    except KeyboardInterrupt:
        print()
        print_info("Goodbye!")
        sys.exit(0)
