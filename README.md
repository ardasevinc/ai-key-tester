# AI Key Tester

Quick CLI tool for testing AI provider API keys. Currently supports OpenAI (gpt-5-mini by default).

## Installation

```bash
uv sync
```

## Usage

Run the interactive TUI:

```bash
uv run ai-key-tester
```

Or run as a module:

```bash
uv run python -m ai_key_tester
```

## Features

- 🎨 Interactive keyboard-navigable TUI (questionary)
- ✅ Tests OpenAI keys with minimal API calls
- 🎯 Support for multiple models (gpt-5-mini, gpt-4o, gpt-4o-mini, gpt-3.5-turbo)
- 🌈 Colored output with rich formatting
- 🔐 Secure password input for API keys
- 💡 Environment variable support (`OPENAI_API_KEY`)
- 📊 Detailed error messages with actionable suggestions

## Error Handling

The tool recognizes and provides specific guidance for:

- Authentication errors (invalid keys)
- Rate limit errors (quota exceeded)
- Model access errors (key doesn't have access to specific models)
- Network errors
- Generic API errors

## Project Structure

```
ai-key-tester/
├── docs/
│   └── first-design.md      # Architecture and design decisions
├── src/
│   └── ai_key_tester/
│       ├── __init__.py
│       ├── __main__.py      # Entry point
│       ├── cli.py           # TUI logic
│       ├── testers/
│       │   ├── __init__.py
│       │   ├── base.py      # Abstract base class
│       │   └── openai.py    # OpenAI implementation
│       └── utils/
│           ├── __init__.py
│           └── output.py    # Rich formatting
├── pyproject.toml
└── README.md
```

## Future Plans

See [docs/first-design.md](docs/first-design.md) for:
- Multi-provider support (Anthropic, Google, etc.)
- Batch key testing
- Detailed diagnostics (latency, costs)
- Key rotation testing
