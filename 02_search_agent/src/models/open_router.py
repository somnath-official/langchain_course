from langchain_openrouter import ChatOpenRouter

models={
    "nvidia/nemotron-3-ultra-550b-a55b:free": {"tag": "nvidia/nemotron-3-ultra-550b-a55b:free"}
}

open_router_llm = ChatOpenRouter(model=models["nvidia/nemotron-3-ultra-550b-a55b:free"]["tag"])
