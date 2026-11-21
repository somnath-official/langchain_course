# 01 - Basic LangChain App

This example is the first lesson in the LangChain course. It demonstrates the core flow of a chat-model application:

1. Load environment variables.
2. Provide source text.
3. Construct a prompt template.
4. Select a chat model.
5. Pipe the prompt into the model.
6. Invoke the resulting LangChain chain.
7. Print the model's text response.

The app uses a sample biography as source information and asks the model to return:

- A short summary
- Two interesting facts

## Files

```text
01_basic_app/
├── main.py
├── README.md
├── libs/
│   ├── information.py
│   └── prompt_template.py
└── models/
    ├── gemini.py
    ├── groq.py
    ├── ollama.py
    └── openai.py
```

### `main.py`

The entry point:

- Calls `load_dotenv()` to load variables from `.env`
- Imports the biography text from `libs/information.py`
- Imports the prompt text from `libs/prompt_template.py`
- Creates a `PromptTemplate` with an `information` input
- Imports the configured chat-model objects
- Builds a chain with `summary_prompt_template | llm`
- Invokes the chain with the biography
- Prints `response.content`

The current prompt is intentionally simple; it does not use structured output or streaming.

### `libs/information.py`

Contains the `information` variable, a multiline string describing Elon Reeve Musk. This text is passed to the prompt as the value for the `{information}` template variable.

### `libs/prompt_template.py`

Contains the `summary_template` variable. It asks the model to:

1. Create a short summary.
2. Return two interesting facts.

The template includes `{information}`, which `PromptTemplate` replaces with the value passed to `chain.invoke()`.

### Provider Modules

| Module | Integration | Default configuration |
| --- | --- | --- |
| `models/groq.py` | `ChatGroq` | `allam-2-7b`, temperature `0` |
| `models/openai.py` | `ChatOpenAI` | `gpt-4.1-mini`, temperature `0` |
| `models/gemini.py` | `ChatGoogleGenerativeAI` | `gemini-3.8-flash`, temperature `0` |
| `models/ollama.py` | `ChatOllama` | `gemma4:latest`, temperature `0` |

Temperature `0` makes responses more deterministic, though provider output can still vary with model behavior.

## Prerequisites

Install the project dependencies from the repository root:

```bash
cd ..
uv sync
```

Then configure `.env`:

```bash
cp ../.env.example ../.env
```

The Groq provider is active by default, so set `GROQ_API_KEY` for the unmodified app:

```dotenv
GROQ_API_KEY=your-groq-api-key
```

The provider name and key requirements are described below.

## Run the App

From the repository root:

```bash
uv run python 01_basic_app/main.py
```

From inside this example directory:

```bash
cd 01_basic_app
uv run python main.py
```

The second form uses a virtual environment if it inherits the parent project environment through `uv`.

## Provider Setup

### Groq - Default

Set:

```dotenv
GROQ_API_KEY=your-groq-api-key
```

The active model is imported with:

```python
from models.groq import groq_llm
```

### OpenAI

Set:

```dotenv
OPENAI_API_KEY=your-openai-api-key
```

Change the active model in `main.py`:

```python
llm = openai_llm
```

The module currently uses `gpt-4.1-mini`.

### Google Gemini

Set:

```dotenv
GOOGLE_API_KEY=your-google-api-key
```

Change the active model in `main.py`:

```python
llm = gemini_llm
```

The module currently uses `gemini-3.8-flash`.

### Ollama - Local

Ollama does not require a hosted API key, but it must be installed and running locally.

```bash
ollama serve
ollama pull gemma4:latest
ollama list
```

Change the active model in `main.py`:

```python
llm = ollama_llm
```

The Ollama module also defines named aliases:

```python
models = {
    "gemma3_1b": "gemma3:1b",
    "gemma4_latest": "gemma4:latest",
}
```

Change the key passed to `ChatOllama` if you want to use another local model.

## How the Chain Works

`main.py` imports the source text, prompt template, and provider models by module:

```python
from libs.information import information
from libs.prompt_template import summary_template
from models.gemini import gemini_llm
from models.groq import groq_llm
from models.ollama import ollama_llm
from models.openai import openai_llm
```

`PromptTemplate` validates and formats a dictionary containing a template variable:

```python
summary_prompt_template = PromptTemplate(
    input_variables=["information"],
    template=summary_template,
)
```

The pipe operator creates a LangChain runnable chain:

```python
chain = summary_prompt_template | llm
```

Calling `invoke()` performs the full sequence:

```python
response = chain.invoke(input={"information": information})
print(response.content)
```

The prompt template replaces `{information}` with the biography, then sends the resulting prompt to the selected chat model.

## Switching Models

Open `main.py` and replace:

```python
llm = groq_llm
```

with one of:

```python
llm = openai_llm
llm = gemini_llm
llm = ollama_llm
```

Keep only the provider credential associated with the selected model. The provider modules are already imported, but importing a module does not send an API request.

## Expected Output

The exact wording depends on the model. A typical result has this shape:

```text
Summary:
A concise overview of the person's career and public life.

Interesting facts:
1. ...
2. ...
```

The app prints `AIMessage.content`, not the complete LangChain response metadata.

## Optional LangSmith Tracing

Tracing can be enabled in `.env`:

```dotenv
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_PROJECT=langchain-course
```

When tracing is enabled, runnable inputs and outputs may be sent to LangSmith. Disable tracing or omit LangSmith variables when processing sensitive information.

## Troubleshooting

### `GROQ_API_KEY` is missing

Create `.env` in the repository root and add a valid Groq key, or switch `main.py` to a provider that you have configured.

### `ModuleNotFoundError` for `libs` or `models`

Run the app using `uv run` from the repository root:

```bash
uv run python 01_basic_app/main.py
```

Confirm that `libs/information.py`, `libs/prompt_template.py`, and the `models/` modules exist. The imports are resolved relative to the `01_basic_app` script directory.

### API key or authentication error

- Confirm the key is valid.
- Confirm it belongs to the provider selected in `main.py`.
- Check for accidental quotes or whitespace in `.env`.
- Restart the process after changing environment variables.

### Model not found or unsupported

Provider model names change over time. Verify the name in the provider catalog and update `main.py` or the relevant file in `models/`.

### Ollama connection refused

Start the service and confirm the model exists:

```bash
ollama serve
ollama pull gemma4:latest
```
