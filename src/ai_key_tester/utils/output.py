"""Output formatting utilities using rich."""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def print_success(message: str, details: dict[str, str] | None = None) -> None:
    """Print a success message with optional details.

    Args:
        message: Main success message
        details: Optional dict of key-value pairs to display
    """
    console.print(f"[bold green]✓[/bold green] {message}", style="green")

    if details:
        console.print()
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column(style="dim")
        table.add_column(style="bold")

        for key, value in details.items():
            table.add_row(f"{key}:", value)

        console.print(table)


def print_error(message: str, suggestion: str | None = None) -> None:
    """Print an error message with optional suggestion.

    Args:
        message: Error message
        suggestion: Optional suggestion to help resolve the error
    """
    console.print(f"[bold red]✗[/bold red] {message}", style="red")

    if suggestion:
        console.print(f"[dim]💡 {suggestion}[/dim]")


def print_info(message: str) -> None:
    """Print an informational message.

    Args:
        message: Info message
    """
    console.print(f"[bold blue]ℹ[/bold blue] {message}", style="blue")


def print_title() -> None:
    """Print the application title banner."""
    title = Panel(
        "[bold cyan]AI Key Tester[/bold cyan]\n[dim]Validate your API keys[/dim]",
        border_style="cyan",
        padding=(1, 2),
    )
    console.print()
    console.print(title)
    console.print()
