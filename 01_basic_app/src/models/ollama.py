from langchain_ollama import ChatOllama

models = {"gemma3_1b": "gemma3:1b", "gemma4_latest": "gemma4:latest"}

ollama_llm = ChatOllama(model=models["gemma4_latest"], temperature=0)
