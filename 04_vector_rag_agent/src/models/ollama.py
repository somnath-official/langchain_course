from langchain_ollama import ChatOllama, OllamaEmbeddings

models = {
    "gemma4_latest": {
        "tag": "gemma4:latest",
        "capabilities": [
            "completion",
            "tools",
            "thinking"
        ]
    },
    "qwen3.5_9b": {
        "tag": "qwen3.5:9b",
        "capabilities": [
            "completion",
            "vision",
            "tools",
            "thinking"
        ]
    },
    "ornith-1.5_9b": {
        "tag": "ornith-1.5:9b",
        "capabilities": [
            "tools",
            "thinking",
            "completion",
            "vision"
        ]
    },
    "bonsai-2_4b": {
        "tag": "bonsai-2:4b",
        "capabilities": [
            "completion",
            "vision",
            "tools",
            "thinking"
        ]
    },
    "deepseek-r1_8b": {
        "tag": "deepseek-r1:8b",
        "capabilities": [
            "tools",
            "thinking",
            "completion"
        ]
    },
    "qwen3:4b": {
        "tag": "qwen3:4b",
        "capabilities": [
            "completion",
            "tools",
            "thinking"
        ]
    },
    "qwen3:1.7b": {
        "tag": "qwen3:1.7b",
        "capabilities": [
            "completion",
            "tools",
            "thinking"
        ]
    },
    "deepseek-r1:1.5b": {
        "tag": "deepseek-r1:1.5b",
        "capabilities": [
            "tools",
            "thinking",
            "completion"
        ]
    },
    "functiongemma:270m": {
        "tag": "functiongemma:270m",
        "capabilities": [
            "completion",
            "tools"
        ]
    },
    "lfm2.5-thinking:1.2b": {
        "tag": "lfm2.5-thinking:1.2b",
        "capabilities": [
            "completion",
            "tools",
            "thinking"
        ]
    }
}
embedding_config = {
    "model": "nomic-embed-text:v1.5",
    "embedding_length":768,
    "context_length":2048
}

ollama_llm = ChatOllama(model=models["bonsai-2_4b"]["tag"])
ollama_embeddings = OllamaEmbeddings(model=embedding_config['model'])