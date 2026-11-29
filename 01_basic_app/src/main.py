from dotenv import load_dotenv

load_dotenv()

from langchain_core.prompts import PromptTemplate

from libs.information import information
from libs.prompt_template import summary_template
from llm import llm


def main():
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    chain = summary_prompt_template | llm

    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
