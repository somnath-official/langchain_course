from langchain_groq import ChatGroq

models={
    "allam-2-7b": { "tag": "allam-2-7b" },
}

groq_llm = ChatGroq(model=models["allam-2-7b"]["tag"])
