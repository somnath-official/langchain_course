from dotenv import load_dotenv

load_dotenv()

from langchain_core.messages import HumanMessage

from agent import agent


def main():
    result = agent.invoke(
        {"messages": HumanMessage(content="What is the weather in Kolkata today?")}
    )

    print(result)


if __name__ == "__main__":
    main()
