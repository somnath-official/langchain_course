import os
from dotenv import load_dotenv
load_dotenv()

from tavily import TavilyClient

tavily_client = TavilyClient(
    api_base_url=os.getenv(
        "TAVILY_API_BASE_URL",
        "https://api.tavily.com"
    )
)