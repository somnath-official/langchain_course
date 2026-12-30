# 04_vector_rag_agent: Vector RAG with Pinecone, Ollama Embeddings & LCEL

A LangChain application demonstrating an end-to-end Vector Retrieval-Augmented Generation (RAG) pipeline using **Pinecone** as the vector store, **Ollama** (`nomic-embed-text:v1.5`) for local embeddings, and **Groq** (`allam-2-7b`) for answer generation. It compares three ways of answering a query: raw LLM invocation (no RAG), manual retrieval without LCEL, and a composable **LangChain Expression Language (LCEL)** chain.

---

## Overview

The workflow is split into three scripts under `src/`:

1. **Create Index (`src/create_index.py`)**: Creates a Pinecone serverless index (`aws` / `us-east-1`, `dense`, `cosine`, dimension `768` matching `nomic-embed-text:v1.5`).
2. **Ingest Documents (`src/ingestion.py`)**: Loads `src/gpt-6.3-astra.txt` with `UnstructuredLoader`, splits it into chunks with `CharacterTextSplitter`, generates embeddings via Ollama, and stores the vectors in Pinecone.
3. **Retrieve & Answer (`src/main.py`)**: Queries Pinecone for the top `k=3` relevant chunks and runs the query `"What is GPT-6.3 Astra?"` through three implementations to illustrate the benefits of RAG and LCEL.

```mermaid
flowchart TD
    subgraph S1["1. Index Setup (src/create_index.py)"]
        Cfg["embedding_config (768 dims)"] --> Create["Pinecone create_index<br/>(aws / us-east-1, cosine)"]
    end

    subgraph S2["2. Ingestion (src/ingestion.py)"]
        File["src/gpt-6.3-astra.txt"] --> Loader["UnstructuredLoader"]
        Loader --> Splitter["CharacterTextSplitter<br/>(chunk_size=1000, overlap=0)"]
        Splitter --> Embed["OllamaEmbeddings<br/>(nomic-embed-text:v1.5)"]
        Embed --> Upsert["PineconeVectorStore.from_documents"]
    end

    subgraph S3["3. Query & RAG (src/main.py)"]
        Q["Query: 'What is GPT-6.3 Astra?'"] --> Opt0["Option 0: Raw LLM (No RAG)"]
        Q --> Opt1["Option 1: Manual Retrieval (No LCEL)"]
        Q --> Opt2["Option 2: LCEL Chain<br/>(RunnablePassthrough | prompt | llm | StrOutputParser)"]
    end

    Create --> Upsert --> S3
```

---

## Directory Structure

```text
04_vector_rag_agent/
├── .env.example              # Environment variable template
├── .python-version           # Pinned Python version
├── pyproject.toml            # Project dependencies and metadata
├── uv.lock                   # Locked dependency versions
├── README.md                 # This documentation
└── src/
    ├── create_index.py       # Deletes (if existing) and creates the Pinecone index
    ├── gpt-6.3-astra.txt     # Sample source document for ingestion
    ├── ingestion.py          # Loads, chunks, embeds, and upserts the document
    ├── main.py               # Compares raw LLM, non-LCEL RAG, and LCEL RAG
    └── models/
        ├── gemini.py         # ChatGoogleGenerativeAI (gemini-3.8-flash)
        ├── groq.py           # ChatGroq (allam-2-7b) — default LLM in main.py
        ├── ollama.py         # ChatOllama models & OllamaEmbeddings (nomic-embed-text:v1.5)
        ├── openai.py         # ChatOpenAI (gpt-4.1-mini)
        └── open_router.py    # ChatOpenRouter (nvidia/nemotron-3-ultra-550b-a55b:free)
```

---

## How It Works

### 1. Index Creation (`src/create_index.py`)

[`src/create_index.py`](./src/create_index.py) connects to Pinecone using `PINECONE_API_KEY` and reads `PINECONE_INDEX_NAME` from the environment:

- **Destructive reset**: If the index already exists, it deletes it before recreating it.
- **Configuration**: `cloud="aws"`, `region="us-east-1"`, `vector_type="dense"`, `metric="cosine"`, and `dimension=768` (from `embedding_config["embedding_length"]` in [`src/models/ollama.py`](./src/models/ollama.py)).

### 2. Document Ingestion (`src/ingestion.py`)

[`src/ingestion.py`](./src/ingestion.py) processes the sample document [`src/gpt-6.3-astra.txt`](./src/gpt-6.3-astra.txt):

- **Loading**: `UnstructuredLoader` with `chunking_strategy="basic"` and `max_characters=100000`.
- **Splitting**: `CharacterTextSplitter` with `chunk_size=1000` and `chunk_overlap=0`.
- **Embedding & Storage**: `PineconeVectorStore.from_documents` embeds chunks using `ollama_embeddings` (`nomic-embed-text:v1.5`) and uploads them to `PINECONE_INDEX_NAME`.

### 3. Retrieval Implementations (`src/main.py`)

[`src/main.py`](./src/main.py) initializes `llm = groq_llm` (`allam-2-7b`), wraps the Pinecone index as a retriever with `search_kwargs={"k": 3}`, and executes three comparisons for `query = "What is GPT-6.3 Astra?"`:

| Implementation | Function / Pattern | Summary |
| --- | --- | --- |
| **0. Raw LLM (No RAG)** | `llm.invoke([HumanMessage(content=query)])` | Sends the question directly to the LLM with no retrieved context. |
| **1. Without LCEL** | `retrieval_chain__without_langchain_expression_language` | Manually calls `retriever.invoke`, `format_docs`, `prompt_template.format_messages`, and `llm.invoke`. |
| **2. With LCEL** | `retrieval_chain_with_langchain_expression_language` | Composes `RunnablePassthrough.assign(context=itemgetter("question") \| retriever \| format_docs) \| prompt_template \| llm \| StrOutputParser()`. |

The LCEL approach provides built-in streaming (`stream()`), async (`ainvoke()` / `astream()`), batching (`batch()`), and cleaner composability.

---

## Prerequisites & Environment Setup

1. Install dependencies inside `04_vector_rag_agent/` using `uv`:

   ```bash
   cd 04_vector_rag_agent
   uv sync
   cp .env.example .env
   ```

2. Ensure **Ollama** is running and the embedding model is pulled:

   ```bash
   ollama serve
   ollama pull nomic-embed-text:v1.5
   ```

3. Configure your credentials in `04_vector_rag_agent/.env`:

   ```dotenv
   # Required for default setup (Groq LLM + Pinecone vector store)
   GROQ_API_KEY=your-api-key
   PINECONE_API_KEY=your-api-key
   PINECONE_INDEX_NAME=medium-blogs-embeddings-index

   # Optional depending on the model module you use
   OPENAI_API_KEY=your-api-key
   GOOGLE_API_KEY=your-api-key
   OPENROUTER_API_KEY=your-api-key

   # Optional LangSmith tracing
   LANGSMITH_TRACING=true
   LANGSMITH_API_KEY=your-api-key
   LANGSMITH_PROJECT=04_vector_rag_agent
   ```

---

## Running the Application

Run the scripts in order.

### From `04_vector_rag_agent` Directory (Recommended)

```bash
cd 04_vector_rag_agent

# 1. Create (or recreate) the Pinecone index
uv run python src/create_index.py

# 2. Load, chunk, embed, and ingest src/gpt-6.3-astra.txt
uv run python src/ingestion.py

# 3. Run the RAG comparisons
uv run python src/main.py
```

### From Repository Root

```bash
uv run --directory 04_vector_rag_agent python src/create_index.py
uv run --directory 04_vector_rag_agent python src/ingestion.py
uv run --directory 04_vector_rag_agent python src/main.py
```

> **Note:** `src/create_index.py` deletes the existing index with the same `PINECONE_INDEX_NAME` before creating a new one. Re-run `src/ingestion.py` anytime you recreate the index.

---

## Switching LLM Providers

[`src/main.py`](./src/main.py) defaults to `groq_llm` from [`src/models/groq.py`](./src/models/groq.py). To switch providers, import the desired client in [`src/main.py`](./src/main.py) and reassign `llm`:

| Module | Export | Default Model | Package Status in `pyproject.toml` |
| --- | --- | --- | --- |
| [`src/models/groq.py`](./src/models/groq.py) | `groq_llm` | `allam-2-7b` | Installed (`langchain-groq`) |
| [`src/models/ollama.py`](./src/models/ollama.py) | `ollama_llm` | `bonsai-2:4b` | Installed (`langchain-ollama`) |
| [`src/models/open_router.py`](./src/models/open_router.py) | `open_router_llm` | `nvidia/nemotron-3-ultra-550b-a55b:free` | Installed (`langchain-openrouter`) |
| [`src/models/gemini.py`](./src/models/gemini.py) | `gemini_llm` | `gemini-3.8-flash` | Install with `uv add langchain-google-genai` |
| [`src/models/openai.py`](./src/models/openai.py) | `openai_llm` | `gpt-4.1-mini` | Install with `uv add langchain-openai` |

If you change the embedding model in [`src/models/ollama.py`](./src/models/ollama.py), update `embedding_config["embedding_length"]` to match its vector dimension, then re-run `src/create_index.py` and `src/ingestion.py`.

---

## Troubleshooting

### Ollama Connection Refused or Model Not Found
- Start Ollama with `ollama serve` and verify it responds with `ollama list`.
- Pull the embedding model: `ollama pull nomic-embed-text:v1.5`.
- If using `ollama_llm`, pull the configured tag (default `bonsai-2:4b`).

### Pinecone Dimension Mismatch or Missing Index
- Ensure `src/create_index.py` was run before `src/ingestion.py`.
- Confirm `PINECONE_INDEX_NAME` matches across `.env` and that the index dimension equals `embedding_config["embedding_length"]` (`768` for `nomic-embed-text:v1.5`).

### `AuthenticationError` or Missing Provider Package
- Verify `GROQ_API_KEY` and `PINECONE_API_KEY` are set in `04_vector_rag_agent/.env`.
- If switching to `gemini_llm` or `openai_llm`, install the corresponding integration package via `uv add` and set `GOOGLE_API_KEY` or `OPENAI_API_KEY`.

### `ModuleNotFoundError`
- Run scripts with `uv run python src/<script>.py` from `04_vector_rag_agent/` (or with `--directory 04_vector_rag_agent`) so the `.venv` environment is used and `src/` is on `sys.path`.
