# LangChain Course

A practical Python workspace for learning LangChain through focused, standalone example applications. Each example manages its own Python 3.12 environment with `uv`, LangChain chat-model integrations, and `.env` provider credentials.

## Examples

| Example | Status | Description |
| --- | --- | --- |
| [`01_basic_app`](./01_basic_app/README.md) | Ready | Sends biographical information to a language model to produce a concise summary and two interesting facts. Demonstrates LCEL chain syntax (`prompt \| llm`), prompt templates, and modular chat model provider switching via `llm.py` (Groq, Gemini, OpenAI, Ollama). |
| [`02_search_agent`](./02_search_agent/README.md) | Ready | Builds a tool-calling agent using `langchain.agents.create_agent` and a custom `@tool` `search` function to answer queries (defaults to local Ollama). |

Each example directory contains its own `README.md`, `pyproject.toml`, `uv.lock`, and `.env.example` with dedicated setup and execution instructions.

## Technology Stack

- Python 3.12
- [uv](https://docs.astral.sh/uv/) for virtual environments and dependency management
- LangChain 1.x
- LangChain provider integrations:
  - OpenAI (`langchain-openai`)
  - Google Gemini (`langchain-google-genai`)
  - Groq (`langchain-groq`)
  - Ollama (`langchain-ollama`)
- Tavily search packages (`langchain-tavily`, `tavily-python`) in `02_search_agent`
- `python-dotenv` for loading `.env` configuration
- LangSmith for optional tracing
- Black and isort for Python formatting

## Prerequisites

- Python 3.12 or a compatible `pyenv`/`uv` setup
- `uv` installed
- A provider API key for a hosted model, or a running Ollama installation for the local model

Verify `uv`:

```bash
uv --version
python --version
```

## Installation & Environment Setup

Each example is an independent `uv` project. Navigate into the example directory you want to run, install dependencies, and configure its `.env` file:

```bash
cd 01_basic_app   # or 02_search_agent
uv sync
cp .env.example .env
```

`uv sync` reads the example's `pyproject.toml` and `uv.lock`, creates or updates its local `.venv`, and installs its dependencies.

Edit `.env` inside that example directory and add only the credentials needed by the provider or tools you intend to use:

```dotenv
# OpenAI
OPENAI_API_KEY=your-api-key

# Google Gemini
GOOGLE_API_KEY=your-api-key

# Groq
GROQ_API_KEY=your-api-key

# Optional LangSmith tracing
LANGSMITH_TRACING=false
LANGSMITH_API_KEY=your-api-key
LANGSMITH_PROJECT=01_basic_app

# Tavily (in 02_search_agent/.env.example)
TAVILY_API_KEY=your-api-key
```

Provider setup links are included in each example's `.env.example`. Never commit `.env`; the repository's `.gitignore` excludes local environment files.

## Running the Course Examples

Run an example from its directory:

```bash
cd 01_basic_app
uv run python main.py
```

Or run it from the repository root using `--directory`:

```bash
uv run --directory 01_basic_app python main.py
uv run --directory 02_search_agent python main.py
```

- `01_basic_app` uses Groq by default (configured in `01_basic_app/llm.py`).
- `02_search_agent` uses local Ollama by default (configured in `02_search_agent/agent.py`).

## Project Structure

```text
langchain-course/
├── .gitignore
├── README.md
├── 01_basic_app/
│   ├── .env.example
│   ├── .python-version
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── README.md
│   ├── llm.py
│   ├── main.py
│   ├── libs/
│   │   ├── information.py
│   │   └── prompt_template.py
│   └── models/
│       ├── gemini.py
│       ├── groq.py
│       ├── ollama.py
│       └── openai.py
└── 02_search_agent/
    ├── .env.example
    ├── .python-version
    ├── pyproject.toml
    ├── uv.lock
    ├── README.md
    ├── agent.py
    ├── main.py
    ├── tools.py
    └── models/
        ├── gemini.py
        ├── groq.py
        ├── ollama.py
        └── openai.py
```

## Development

Inside an example directory, format Python files with:

```bash
uv run black .
uv run isort .
```

Check the effective dependency environment:

```bash
uv run python --version
uv pip list
```

Add or remove packages in an example:

```bash
uv add package-name
uv remove package-name
```

## Troubleshooting

### Missing API key

Confirm that `.env` exists inside the example directory you are running and contains the key for the active provider.

### Ollama connection fails

Start Ollama, confirm the local service is running, and verify that the requested model is installed:

```bash
ollama serve
ollama pull gemma4:latest
ollama list
```

### Import or module not found

Run commands through `uv` from the example directory (or with `--directory`):

```bash
uv sync
uv run python main.py
```

Do not use a stale system-wide virtual environment; `uv run` ensures the example's `.venv` is used.

### Hosted provider model unavailable

The model names configured in `models/*.py` must exist for the selected provider account and region. Review the provider's model catalog and update the module if the configured model is retired or unavailable.

## Security

- Keep API keys out of source files and commit history.
- Use `.env.example` only for variable names and placeholder values.
- Rotate credentials if they are accidentally exposed.
- LangSmith tracing may transmit application data to LangSmith; enable it only when appropriate and disable it for sensitive input.
