from langchain_ollama import ChatOllama

models = {
    "gemma3_1b": "gemma3:1b",
    "gemma4_latest": "gemma4:latest",
    "qwen3.5_9b":"qwen3.5:9b"
}

ollama_llm = ChatOllama(model=models["qwen3.5_9b"])
