from langchain.tools import tool
from tavily_client import tavily_client

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily_client.search(query=query)
