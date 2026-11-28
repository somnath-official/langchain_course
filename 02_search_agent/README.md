# 02_search_agent: LangChain Tool-Calling Search Agent

A LangChain agent application demonstrating how to define a custom tool with `@tool`, wire it into `langchain.agents.create_agent`, and invoke the agent with a user message.

---

## Overview

This application creates an agent equipped with a `search` tool (`tools.py`), binds it to a chat model (`agent.py`), and runs a sample weather query (`main.py`). By default, it uses a local Ollama model (`gemma4:latest`).

---

## Directory Structure

```text
02_search_agent/
├── .env.example        # Environment variable template
├── .python-version     # Pinned Python version (3.12)
├── pyproject.toml      # Project dependencies and metadata
├── uv.lock             # Locked dependency versions
├── README.md           # This documentation
├── agent.py            # Agent creation and LLM provider selection
├── main.py             # Application entrypoint
├── tools.py            # Custom @tool definitions
└── models/
    ├── gemini.py       # Google Gemini configuration (ChatGoogleGenerativeAI)
    ├── groq.py         # Groq configuration (ChatGroq)
    ├── ollama.py       # Local Ollama configuration (ChatOllama)
    └── openai.py       # OpenAI configuration (ChatOpenAI)
```

---

## How It Works

### 1. Custom Tool (`tools.py`)
Defines a `search` tool using LangChain's `@tool` decorator:
```python
@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return "Kolkata weather is cold now. Temperature is 24C"
```

### 2. Agent Creation (`agent.py`)
Creates the agent using `create_agent` from `langchain.agents`:
```python
tools = [search]
llm = ollama_llm

agent = create_agent(model=llm, tools=tools)
```

### 3. Execution (`main.py`)
Loads environment variables, sends a `HumanMessage` to the agent, and prints the result dictionary:
```python
result = agent.invoke({
    "messages": HumanMessage(content="What is the weather in Kolkata today?")
})

print(result)
```

### 4. Modular Model Providers (`models/`)

| Provider | File | Model Class | Default Model | Notes |
| --- | --- | --- | --- | --- |
| **Ollama (Local)** | [`models/ollama.py`](./models/ollama.py) | `ChatOllama` | `gemma4:latest` (or `gemma3:1b`) | Default in `agent.py` |
| **Groq** | [`models/groq.py`](./models/groq.py) | `ChatGroq` | `allam-2-7b` | — |
| **Google Gemini** | [`models/gemini.py`](./models/gemini.py) | `ChatGoogleGenerativeAI` | `gemini-3.8-flash` | `temperature=0` |
| **OpenAI** | [`models/openai.py`](./models/openai.py) | `ChatOpenAI` | `gpt-4.1-mini` | `temperature=0` |

---

## Prerequisites & Environment Setup

Install dependencies inside `02_search_agent/` using `uv`:

```bash
cd 02_search_agent
uv sync
cp .env.example .env
```

Since `agent.py` uses `ollama_llm` by default, ensure Ollama is running and the model is pulled:

```bash
ollama serve
ollama pull gemma4:latest
```

If you switch to a hosted provider or integrate Tavily search, configure the relevant keys in `02_search_agent/.env`:

```dotenv
# Optional depending on provider
OPENAI_API_KEY=your-api-key
GOOGLE_API_KEY=your-api-key
GROQ_API_KEY=your-api-key

# Optional LangSmith tracing
LANGSMITH_TRACING=false
LANGSMITH_API_KEY=your-api-key
LANGSMITH_PROJECT=02_search_agent

# Tavily (for live web search integration)
TAVILY_API_KEY=your-api-key
```

---

## Running the Application

### From `02_search_agent` Directory (Recommended)

```bash
cd 02_search_agent
uv run python main.py
```

### From Repository Root

```bash
uv run --directory 02_search_agent python main.py
```

---

## Switching LLM Providers

[`agent.py`](./agent.py) defaults to local Ollama (`llm = ollama_llm`). To switch providers, import the desired model in [`agent.py`](./agent.py) and update `llm`:

```python
from models.gemini import gemini_llm
from models.groq import groq_llm
from models.ollama import ollama_llm
from models.openai import openai_llm

llm = groq_llm  # or gemini_llm, openai_llm, ollama_llm
```

---

## Troubleshooting

### Ollama Connection Refused
- Check whether Ollama is running with `ollama list` or start it with `ollama serve`.
- Make sure the configured model is installed: `ollama pull gemma4:latest`.

### `AuthenticationError` / Missing API Key
- If you switched `llm` to a hosted provider (`groq_llm`, `gemini_llm`, or `openai_llm`), verify that `02_search_agent/.env` contains the corresponding API key.

### ModuleNotFoundError
- Always run the script via `uv run python ...` from `02_search_agent/` (or with `--directory 02_search_agent`) so the virtual environment dependencies from `pyproject.toml` are available.
