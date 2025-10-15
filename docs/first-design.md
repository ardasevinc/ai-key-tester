# AI Key Tester - First Design

## Overview

A lightweight CLI tool for testing AI provider API keys. V1 focuses on OpenAI, with architecture designed for future multi-provider support.

## Core Requirements

1. **Interactive TUI** - keyboard-navigable menu system (à la pnpm create, astro init)
2. **Key Testing** - validate OpenAI keys with a simple test request
3. **Clear Feedback** - colored logging for success/error states
4. **Quick & Ephemeral** - no config persistence, just test and go

## Architecture

### Entry Point
```
main.py (or __main__.py in package)
├── Show welcome/title
├── Main menu loop
└── Route to selected action
```

### Menu Structure (V1)
```
┌─────────────────────────────────┐
│   AI Key Tester                 │
├─────────────────────────────────┤
│ > Test OpenAI Key               │
│   Exit                          │
└─────────────────────────────────┘
```

### Flow: Test OpenAI Key
1. **Prompt for API Key** (masked input)
2. **Optional Model Selection** (default: gpt-4o-mini)
   - gpt-4o-mini
   - gpt-4o
   - gpt-3.5-turbo
3. **Execute Test Request**
   - Prompt: "Say 'Hello, World!' to confirm you're working."
   - Max tokens: 10 (keep it cheap)
   - Temperature: 0.7
4. **Display Results**
   - ✅ Success: Show response text + model used + tokens
   - ❌ Failure: Show error type + message + suggestion

## Technology Stack

### Core Libraries
- **questionary** - TUI prompts (cleaner API than inquirer, similar feel to pnpm)
- **openai** - Official OpenAI Python SDK
- **rich** - Terminal formatting and colored output (pythonic, powerful)

### Why These?
- `questionary`: Best combo of aesthetics + ease of use for prompt-style TUIs
- `openai`: Official SDK = best compatibility + forward-compat
- `rich`: Native Python, handles colors + formatting + tables elegantly

## Error Handling Strategy

### Error Categories
1. **Authentication Errors** (401)
   - Message: "Invalid API key. Check your key and try again."
   - Color: Red

2. **Rate Limit Errors** (429)
   - Message: "Rate limit exceeded. Key works but quota exhausted."
   - Color: Yellow

3. **Model Errors** (404)
   - Message: "Model not found. Your key might not have access to {model}."
   - Color: Yellow

4. **Network Errors**
   - Message: "Network error: {details}. Check your connection."
   - Color: Red

5. **Generic API Errors**
   - Message: "API error: {message}"
   - Color: Red

### Success Output
```
✓ Success! Your OpenAI key is valid.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Model:     gpt-4o-mini
Response:  Hello, World! I'm working perfectly.
Tokens:    8
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Future Extensibility

### Multi-Provider Support (V2+)
Design with abstraction layer:

```python
class ProviderTester(ABC):
    @abstractmethod
    async def test_key(self, api_key: str, model: str) -> TestResult

class OpenAITester(ProviderTester):
    # Implementation

class AnthropicTester(ProviderTester):
    # Future implementation
```

### Potential Features
- [ ] Batch key testing (test multiple keys at once)
- [ ] Config file support (store provider preferences)
- [ ] Detailed diagnostics (latency, token costs, etc.)
- [ ] Key rotation testing (test all keys in rotation)
- [ ] Support for Anthropic, Google, Cohere, etc.

## Project Structure

```
ai-key-tester/
├── docs/
│   └── first-design.md
├── src/
│   └── ai_key_tester/
│       ├── __init__.py
│       ├── __main__.py          # Entry point
│       ├── cli.py               # TUI logic
│       ├── testers/
│       │   ├── __init__.py
│       │   ├── base.py          # Abstract base
│       │   └── openai.py        # OpenAI implementation
│       └── utils/
│           ├── __init__.py
│           └── output.py        # Rich formatting utilities
├── pyproject.toml
└── README.md
```

## Implementation Order

1. ✓ Design doc (you are here)
2. Install dependencies via uv
3. Implement output utilities (rich formatting)
4. Implement OpenAI tester
5. Implement CLI/TUI layer
6. Wire everything together in __main__
7. Test end-to-end

## Design Decisions & Rationale

### Why No Config Persistence?
Keep it simple for V1. This is a quick diagnostic tool, not a key manager. User can rerun as needed.

### Why gpt-4o-mini Default?
- Cheapest option
- Fast response
- Good enough to verify key validity
- Most users have access

### Why Rich over colorama/termcolor?
- More features (tables, progress bars, markdown)
- Better maintained
- Pythonic API
- Future-proof for more complex output

### Why questionary over inquirer/prompt_toolkit directly?
- Cleaner API
- Better defaults
- Similar UX to modern installers
- Less boilerplate

## Open Questions

1. Should we support env var fallback for API keys? (e.g., `OPENAI_API_KEY`)
   - **Decision**: Yes, check env var first, offer to use it or enter new one

2. Should we show token cost estimates?
   - **Decision**: V2 feature, nice-to-have

3. Should we offer to test multiple models in sequence?
   - **Decision**: V2 feature, keep V1 simple

## Notes

- Keep dependencies minimal
- Prioritize UX polish (this is a dev tool, make it feel good)
- Error messages should be actionable
- Consider async API calls for future batch testing support
