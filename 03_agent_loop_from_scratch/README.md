# 03_agent_loop_from_scratch: Manual ReAct Agent Loop with Tool Calling

A LangChain application demonstrating how to build a ReAct-style tool-calling agent loop from scratch without high-level agent wrappers such as `create_agent`. It wires `init_chat_model`, `bind_tools`, `@tool`, `ToolMessage`, and optional LangSmith `@traceable` tracing into a manual execution loop.

---

## Overview

This application implements a shopping assistant that answers the query *"What is the price of the keyboard after applying discount?"* by executing a multi-step tool-calling loop:

1. Look up the current user's membership tier (`get_current_user`).
2. Look up the requested product's base price (`get_product_by_name`).
3. Calculate the discounted price using the user's tier (`apply_discount_by_tier`).

Instead of delegating control flow to a built-in agent executor, `run_agent` in [`src/agent.py`](./src/agent.py) manages the conversation history (`SystemMessage`, `HumanMessage`, `AIMessage`, and `ToolMessage`), dispatches tool calls via `tool_dictionary`, and loops until the model returns a final answer or reaches `MAX_EXECUTIONS` (`10`).

```mermaid
flowchart TD
    Start["Start: [SYSTEM_MESSAGE, HumanMessage]"] --> Invoke["llm_with_tools.invoke(messages)"]
    Invoke --> Check{"ai_message.tool_calls?"}
    Check -- "No" --> Return["Print & return ai_message.content"]
    Check -- "Yes" --> LoopTools["For each tool_call in tool_calls"]
    LoopTools --> Lookup["Lookup tool in tool_dictionary"]
    Lookup --> Exec["observation = tool_function.invoke(args)"]
    Exec --> Append["Append ai_message & ToolMessage(observation, tool_call_id)"]
    Append --> Iter{"iteration < MAX_EXECUTIONS?"}
    Iter -- "Yes" --> Invoke
    Iter -- "No" --> MaxErr["Print max iterations error & return None"]
```

---

## Directory Structure

```text
03_agent_loop_from_scratch/
├── .env.example        # Environment variable template
├── .python-version     # Pinned Python version (3.12)
├── pyproject.toml      # Project dependencies and metadata
├── uv.lock             # Locked dependency versions
├── README.md           # This documentation
└── src/
    ├── agent.py        # Manual ReAct loop (run_agent) and system prompt
    ├── data.py         # Sample in-memory products, discounts, and user data
    ├── llm.py          # Chat model initialization and tool binding
    ├── main.py         # Application entrypoint
    ├── schemas.py      # TypedDict schemas (Product, Discount, User)
    └── tools.py        # Custom @tool definitions and tool_dictionary
```

---

## How It Works

### 1. Schemas & Sample Data (`src/schemas.py`, `src/data.py`)

[`src/schemas.py`](./src/schemas.py) defines `TypedDict` contracts for `Product`, `Discount`, and `User`, and [`src/data.py`](./src/data.py) populates in-memory sample records:

- **Products**: `Laptop` (`1000.00`), `Camera` (`500.00`), `Keyboard` (`350.00`)
- **Discounts**: `bronze` (`5%`), `silver` (`20%`), `gold` (`30%`)
- **Current User**: `Somnath Sardar` (`test@example.com`, tier `gold`)

### 2. Custom Tools (`src/tools.py`)

[`src/tools.py`](./src/tools.py) defines five tools using LangChain's `@tool` decorator and exposes `available_tools` and `tool_dictionary` (`{t.name: t for t in available_tools}`):

| Tool | Signature | Description |
| --- | --- | --- |
| `get_current_user` | `() -> User` | Returns the active user record (`Somnath Sardar`, `gold` tier). |
| `get_product_by_name` | `(name: str) -> Product \| None` | Case-insensitive lookup for a single product by name. |
| `get_all_products` | `() -> list[Product]` | Returns the full list of available products. |
| `apply_discount_by_tier` | `(price: float, tier: str) -> float` | Applies the matching tier's percentage discount to `price`. |
| `get_all_discounts` | `() -> list[Discount]` | Returns all configured tier discounts. |

### 3. Model Initialization & Tool Binding (`src/llm.py`)

[`src/llm.py`](./src/llm.py) initializes the chat model via `init_chat_model` and binds `available_tools`:

```python
MODEL = "gemma4:latest"
PROVIDER = "ollama"

llm = init_chat_model(model=f"{PROVIDER}:{MODEL}")
llm_with_tools = llm.bind_tools(tools=available_tools)
```

### 4. Manual ReAct Loop (`src/agent.py`)

[`src/agent.py`](./src/agent.py) defines `SYSTEM_MESSAGE`, `MAX_EXECUTIONS = 10`, and `run_agent(question: str)` decorated with `@traceable(name="Langchain REACT loop")`:

- `SYSTEM_MESSAGE` instructs the model to never assume data and strictly follow three steps: `get_current_user` → `get_product_by_name` → `apply_discount_by_tier`.
- On each iteration (`1` to `MAX_EXECUTIONS`), `llm_with_tools.invoke(messages)` is called.
- If `ai_message.tool_calls` is empty, `ai_message.content` is printed and returned as the final answer.
- Otherwise, each requested tool is resolved from `tool_dictionary`, invoked with `tool_arguments`, and both `ai_message` and `ToolMessage(content=str(observation), tool_call_id=tool_call_id)` are appended to `messages`.

### 5. Entrypoint (`src/main.py`)

[`src/main.py`](./src/main.py) loads environment variables with `load_dotenv()` and runs:

```python
run_agent(question="What is the price of the keyboard after applying discount?")
```

---

## Prerequisites & Environment Setup

Install dependencies inside `03_agent_loop_from_scratch/` using `uv`:

```bash
cd 03_agent_loop_from_scratch
uv sync
cp .env.example .env
```

Since [`src/llm.py`](./src/llm.py) uses `ollama:gemma4:latest` by default, ensure Ollama is running and the model is pulled:

```bash
ollama serve
ollama pull gemma4:latest
```

If you switch to a hosted provider or enable LangSmith tracing, configure the relevant keys in `03_agent_loop_from_scratch/.env`:

```dotenv
# Optional depending on provider
OPENAI_API_KEY=your-api-key
GOOGLE_API_KEY=your-api-key
GROQ_API_KEY=your-api-key
OPENROUTER_API_KEY=your-api-key

# Optional LangSmith tracing
LANGSMITH_TRACING=false
LANGSMITH_API_KEY=your-api-key
LANGSMITH_PROJECT=03_agent_loop_from_scratch
```

---

## Running the Application

### From `03_agent_loop_from_scratch` Directory (Recommended)

```bash
cd 03_agent_loop_from_scratch
uv run python src/main.py
```

### From Repository Root

```bash
uv run --directory 03_agent_loop_from_scratch python src/main.py
```

### Expected Behavior

For the default question (`"What is the price of the keyboard after applying discount?"`) and sample data:
1. Iteration 1 calls `get_current_user()` → returns `gold` tier.
2. Iteration 2 calls `get_product_by_name(name="Keyboard")` → returns price `350.0`.
3. Iteration 3 calls `apply_discount_by_tier(price=350.0, tier="gold")` → returns `245.0` (30% off).
4. Iteration 4 returns the final answer stating the discounted price is `245.0`.

---

## Switching LLM Providers

[`src/llm.py`](./src/llm.py) uses `init_chat_model(model=f"{PROVIDER}:{MODEL}")`. To switch providers, update `PROVIDER` and `MODEL` in [`src/llm.py`](./src/llm.py):

```python
MODEL = "gemma4:latest"
PROVIDER = "ollama"
```

- `langchain-ollama` and `langchain-openrouter` are already included in [`pyproject.toml`](./pyproject.toml).
- To use other providers (such as `openai`, `google_genai`, or `groq`), install the corresponding `langchain-*` integration package with `uv add` and set the matching API key in `.env`.

---

## Troubleshooting

### Ollama Connection Refused
- Check whether Ollama is running with `ollama list` or start it with `ollama serve`.
- Verify the default model is pulled: `ollama pull gemma4:latest`.

### `AuthenticationError` or Missing Provider Package
- If you changed `PROVIDER` in [`src/llm.py`](./src/llm.py), verify that `03_agent_loop_from_scratch/.env` contains the required API key and that the provider's `langchain-*` package is installed in the project environment.

### `ModuleNotFoundError`
- Always run the script via `uv run python src/main.py` from `03_agent_loop_from_scratch/` (or with `--directory 03_agent_loop_from_scratch`) so the `.venv` dependencies from [`pyproject.toml`](./pyproject.toml) are used and `src/` is on `sys.path`.

### `ValueError: Tool: ... not found.`
- Ensure the tool name emitted by the model exists in `tool_dictionary` in [`src/tools.py`](./src/tools.py) and that the selected model supports tool calling.

### Max Iterations Reached Without Final Answer
- `MAX_EXECUTIONS` in [`src/agent.py`](./src/agent.py) caps the loop at `10` iterations. If a smaller local model loops without converging, try a stronger tool-calling model or increase `MAX_EXECUTIONS`.
