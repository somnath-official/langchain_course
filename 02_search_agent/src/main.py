from dotenv import load_dotenv

load_dotenv()

from langchain_core.messages import HumanMessage

from agent import agent


def main():
    query=input("Enter your search query: ")
    result = agent.invoke(
        {"messages": HumanMessage(content=query)}
    )

    print(result)


if __name__ == "__main__":
    main()
