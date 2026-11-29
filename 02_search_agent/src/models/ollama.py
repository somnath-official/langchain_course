from langchain_ollama import ChatOllama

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
    }
}

ollama_llm = ChatOllama(model=models["ornith-1.5_9b"]["tag"])
