import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from models.ollama import ollama_embeddings

file_path=str(Path(__file__).with_name("gpt-6.3-astra.txt"))
index_name = os.environ.get('PINECONE_INDEX_NAME')

if __name__ == "__main__":
    print("Starting Ingestion...")

    # create document loader
    document_loader = UnstructuredLoader(
        file_path=file_path,
        chunking_strategy="basic",
        max_characters=100000,
    )
    documents = document_loader.load()

    print("Splitting...")

    text_splitter = CharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0,
    )
    texts = text_splitter.split_documents(documents)
    print(f"created {len(texts)} chunks")

    print("Ingesting...")

    PineconeVectorStore.from_documents(
        documents=texts,
        embedding=ollama_embeddings,
        index_name=index_name,
    )

    print("Finished")
