# LangChain Course

A practical Python workspace for learning LangChain through a set of focused example applications. The project uses Python 3.12, `uv` for dependency and environment management, LangChain chat-model integrations, and environment variables for provider credentials.

## Examples

| Example | Status | Description |
| --- | --- | --- |
| [`01_basic_app`](./01_basic_app/README.md) | Ready | Sends biographical information to a language model to produce a concise summary and two interesting facts. Demonstrates LCEL chain syntax (`prompt \| llm`), prompt templates, and modular chat model provider switching (Groq, Gemini, OpenAI, Ollama). |
| [`02_langchain_react_agent`](./02_langchain_react_agent) | In Progress | Implementation of a ReAct (Reasoning + Acting) agent with LangChain. |

Each example directory contains its own dedicated `README.md` with in-depth implementation notes, architectural breakdown, and execution guides.

## Technology Stack

- Python 3.12
- [uv](https://docs.astral.sh/uv/) for virtual environments and dependency management
- LangChain 1.x
- LangChain provider integrations:
  - OpenAI
  - Google Gemini
  - Groq
  - Ollama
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

## Installation

Clone or download the repository, then run:

```bash
cd langchain-course
uv sync
```

`uv sync` reads `pyproject.toml` and `uv.lock`, creates or updates `.venv`, and installs the project dependencies.

To activate the environment manually:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Environment Configuration

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add only the credentials needed by the provider you intend to use:

```dotenv
# OpenAI
OPENAI_API_KEY=your-openai-api-key

# Google Gemini
GOOGLE_API_KEY=your-google-api-key

# Groq
GROQ_API_KEY=your-groq-api-key

# Optional LangSmith tracing
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_PROJECT=langchain-course
```

Provider setup links are included in `.env.example`. Never commit `.env`; the repository's `.gitignore` excludes local environment files.

## Running the Course Examples

Run an example from the repository root:

```bash
uv run python 01_basic_app/main.py
```

The basic app currently uses Groq by default. It loads `.env`, builds a `PromptTemplate`, pipes it into a chat model, invokes the chain, and prints `response.content`.

## Project Structure

```text
langchain-course/
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
├── 01_basic_app/
│   ├── README.md
│   ├── main.py
│   ├── libs/
│   │   ├── information.py
│   │   └── prompt_template.py
│   └── models/
│       ├── gemini.py
│       ├── groq.py
│       ├── ollama.py
│       └── openai.py
└── 02_langchain_react_agent/
```

## Available Dependencies

The root dependencies are declared in `pyproject.toml`:

| Package | Purpose |
| --- | --- |
| `langchain` | Core LangChain APIs |
| `langchain-openai` | OpenAI chat models |
| `langchain-google-genai` | Google Gemini chat models |
| `langchain-groq` | Groq chat models |
| `langchain-ollama` | Ollama chat models |
| `python-dotenv` | `.env` loading |
| `black` | Code formatting |
| `isort` | Import sorting |

## Development

Format Python files:

```bash
uv run black .
uv run isort .
```

Check the effective dependency environment:

```bash
uv run python --version
uv pip list
```

When adding a package:

```bash
uv add package-name
```

When removing a package:

```bash
uv remove package-name
```

## Troubleshooting

### Missing API key

Confirm that `.env` exists in the repository root and contains the key for the active provider. Also ensure that `load_dotenv()` can locate the file from the directory where you launch the script.

### Ollama connection fails

Start Ollama, confirm the local service is running, and verify that the requested model is installed:

```bash
ollama serve
ollama pull gemma4:latest
ollama list
```

### Import or module not found

Run commands through `uv`:

```bash
uv sync
uv run python 01_basic_app/main.py
```

Do not use a stale system-wide virtual environment; `uv run` ensures the workspace environment is used.

### Hosted provider model unavailable

The model names configured in `models/*.py` must exist for the selected provider account and region. Review the provider's model catalog and update the module if the configured model is retired or unavailable.

## Security

- Keep API keys out of source files and commit history.
- Use `.env.example` only for variable names and placeholder values.
- Rotate credentials if they are accidentally exposed.
- LangSmith tracing may transmit application data to LangSmith; enable it only when appropriate and disable it for sensitive input.
