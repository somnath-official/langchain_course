import os
from dotenv import load_dotenv
load_dotenv()

from pinecone import Pinecone, ServerlessSpec
from models.ollama import embedding_config

cloud="aws"
region="us-east-1"
pinecone_client = Pinecone(api_key=os.environ.get('PINECONE_API_KEY'))
index_name = os.environ.get('PINECONE_INDEX_NAME')
embedding_length = embedding_config['embedding_length']

if __name__ == "__main__":
    print(f"Cloud='{cloud}'\nRegion='{region}'")

    # Check if the index already exists
    if pinecone_client.has_index(index_name):
        print(f"Index '{index_name}' already exists. Deleting...")
        pinecone_client.delete_index(index_name)
        print(f"Index '{index_name}' is deleted.")

    print(f"Creating index '{index_name}'")

    # Create a new index with the specified parameters
    pinecone_client.create_index(
        name=index_name,
        vector_type="dense",
        dimension=embedding_length,
        metric="cosine", # cosine | euclidean | dotproduct
        spec=ServerlessSpec(
            cloud=cloud,
            region=region
        )
    )

    print(f"Index {index_name} is created")