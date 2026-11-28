# 01_basic_app: LangChain LCEL & Multi-Provider Chat App

An introductory LangChain application demonstrating **LangChain Expression Language (LCEL)**, dynamic prompt templating, modular chat model configurations, and provider switching across OpenAI, Google Gemini, Groq, and Ollama.

---

## Overview

This application takes biographical text regarding a person (defined in `libs/information.py`), injects it into a `PromptTemplate` (`libs/prompt_template.py`), passes it through an LCEL pipeline (`prompt | llm`), and asks the language model to generate:
1. A concise summary of the person.
2. Two interesting facts about them.

---

## Directory Structure

```text
01_basic_app/
├── .env.example              # Environment variable template
├── .python-version           # Pinned Python version (3.12)
├── pyproject.toml            # Project dependencies and metadata
├── uv.lock                   # Locked dependency versions
├── README.md                 # This documentation
├── llm.py                    # Active LLM provider selection
├── main.py                   # Application entrypoint & LCEL pipeline execution
├── libs/
│   ├── information.py        # Input text dataset (Elon Musk biographical snippet)
│   └── prompt_template.py    # Prompt string template with {information} placeholder
└── models/
    ├── gemini.py             # Google Gemini configuration (ChatGoogleGenerativeAI)
    ├── groq.py               # Groq configuration (ChatGroq)
    ├── ollama.py             # Local Ollama configuration (ChatOllama)
    └── openai.py             # OpenAI configuration (ChatOpenAI)
```

---

## How It Works

### 1. Prompt Engineering (`libs/prompt_template.py`)
Defines the instruction template with variable substitution:
```python
summary_template = """
given the information {information} about a person I want you to create:
1. A short summary
2. two interesting facts about them
"""
```

### 2. LCEL Composition (`main.py`)
The pipeline uses LangChain Expression Language's pipe operator (`|`) to bind the prompt template directly to the chat model imported from `llm.py`:
```python
summary_prompt_template = PromptTemplate(
    input_variables=["information"], template=summary_template
)

chain = summary_prompt_template | llm

response = chain.invoke(input={"information": information})
print(response.content)
```

### 3. Modular Model Providers (`models/` & `llm.py`)
Each provider is isolated in its own module and imported into [`llm.py`](./llm.py):

| Provider | File | Model Class | Default Model |
| --- | --- | --- | --- |
| **Groq** | [`models/groq.py`](./models/groq.py) | `ChatGroq` | `allam-2-7b` |
| **Google Gemini** | [`models/gemini.py`](./models/gemini.py) | `ChatGoogleGenerativeAI` | `gemini-3.8-flash` |
| **OpenAI** | [`models/openai.py`](./models/openai.py) | `ChatOpenAI` | `gpt-4.1-mini` |
| **Ollama (Local)** | [`models/ollama.py`](./models/ollama.py) | `ChatOllama` | `gemma4:latest` (or `gemma3:1b`) |

---

## Prerequisites & Environment Setup

Install dependencies inside `01_basic_app/` using `uv`:

```bash
cd 01_basic_app
uv sync
cp .env.example .env
```

Configure the relevant API keys in `01_basic_app/.env`:

```dotenv
# Required if using OpenAI
OPENAI_API_KEY=your-api-key

# Required if using Google Gemini
GOOGLE_API_KEY=your-api-key

# Required if using Groq
GROQ_API_KEY=your-api-key

# Optional LangSmith tracing
LANGSMITH_TRACING=false
LANGSMITH_API_KEY=your-api-key
LANGSMITH_PROJECT=01_basic_app
```

If using **Ollama**, ensure the local daemon is running and the model is pulled:

```bash
ollama serve
ollama pull gemma4:latest
```

---

## Running the Application

### From `01_basic_app` Directory (Recommended)

```bash
cd 01_basic_app
uv run python main.py
```

### From Repository Root

```bash
uv run --directory 01_basic_app python main.py
```

---

## Switching LLM Providers

[`llm.py`](./llm.py) defaults to Groq (`llm = groq_llm`). To switch providers, update the model assignment in [`llm.py`](./llm.py#L6):

```python
# To use Google Gemini:
llm = gemini_llm

# To use OpenAI:
llm = openai_llm

# To use local Ollama:
llm = ollama_llm

# To use Groq:
llm = groq_llm
```

---

## Example Output

When running the application with the default biography, the output will look similar to:

```text
1. Short Summary:
Elon Musk is an entrepreneur, investor, and business executive who leads companies such as Tesla, SpaceX, xAI, Neuralink, and The Boring Company. He has played a prominent role in global tech, aerospace, and public initiatives.

2. Two Interesting Facts:
- In 2026, he became the first person in history to achieve a net worth exceeding one trillion US dollars following the SpaceX IPO.
- He co-founded Zip2 in 1995 and X.com in 1999, which subsequently merged to become PayPal.
```

---

## Troubleshooting

### `AuthenticationError` / Missing API Key
- Confirm that `01_basic_app/.env` exists and contains the valid key for the chosen provider (`GROQ_API_KEY`, `GOOGLE_API_KEY`, or `OPENAI_API_KEY`).
- Check that the model assignment in `llm.py` corresponds to the provider whose API key you configured.

### Ollama Connection Refused
- If using `ollama_llm`, check whether Ollama is active with `ollama list`.
- Make sure the target model is installed: `ollama pull gemma4:latest`.

### ModuleNotFoundError
- Always run the script via `uv run python ...` from `01_basic_app/` (or with `--directory 01_basic_app`) so the virtual environment dependencies from `pyproject.toml` are available.
