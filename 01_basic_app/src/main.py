from dotenv import load_dotenv

load_dotenv()

from langchain_core.prompts import PromptTemplate
from libs.information import information
from libs.prompt_template import summary_template
from models.gemini import gemini_llm
from models.groq import groq_llm
from models.ollama import ollama_llm
from models.openai import openai_llm


def main():
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = groq_llm

    chain = summary_prompt_template | llm

    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
