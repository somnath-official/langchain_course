import os
from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from operator import itemgetter
from models.ollama import ollama_llm, ollama_embeddings
from models.groq import groq_llm
from langchain_pinecone import PineconeVectorStore

llm = groq_llm
vector_store = PineconeVectorStore(
    index_name=os.environ.get('PINECONE_INDEX_NAME'),
    embedding=ollama_embeddings
)

retriever = vector_store.as_retriever(search_kwargs={"k": 3})    # Limiting to top k=3

prompt_template = ChatPromptTemplate.from_template("""
    Answer the question based on the following context:

    {context}

    Question: {question}

    Provide a detailed answer:"""
)

def format_docs(docs):
    """Format retrieved documents into a single string"""
    return "\n\n".join(doc.page_content for doc in docs)

# ===========================================================================
# IMPLEMENTATION 1: Without LCEL (Simple function-based approach)
# ===========================================================================
def retrieval_chain__without_langchain_expression_language(query: str):
    """
    Simple retrieval hain without LCEL.
    Manually retrieves documents, formats them, and generates a response.

    Limitations:
    - Manual step-by-step execution
    - No built-in streaming support
    - No async suport without additional code
    - harder to compose with other chains
    - More verbose and error-prone
    """

    # Step 1 : Retrieve relevant documents
    docs = retriever.invoke(input=query)

    # Step 2: Format documents into context string
    context = format_docs(docs)

    # Step 3: Format the prompt with context and question
    messages = prompt_template.format_messages(
        context=context,
        question=query,
    )

    # Step 4: Invoke LLM with the formatted messages.
    response = llm.invoke(messages)

    # Step 5: Return the content
    return response

# ==============================================================================
# IMPLEMENTATION 2: With LCEL (Langchain Expression Language) - BETTER APPROACH
# ==============================================================================
def retrieval_chain_with_langchain_expression_language():
    """
    Create a retrieval chain using LCEL (Langchain Expression Language).
    Returns a chain that can be invoked with {"question": "..."}

    Advantages over non-LCEL approach:
    - Declarative and composable: Easy to chain operations wit pipe operator (|)
    - Build-in streaming: chain.stream() works out of the box.
    - buildin async: chain.ainvoke() and chain.astream() available.
    - Batch processing: chain.batch() for multiple inputs
    - Type safety: Better integration with Langchain's type system.
    - Less code: More concise and readable.
    - Resuable: Chain can be saved, shared, and composed with other chains.
    - Better debugging: langchain provides better observability tools.
    """


    """
    This RunnablePassthrough is going to take {"question": "..."} as input and
    return { "question": "...", "context: "..."} as output.

    As Runnable never changes the input but updates the output.
    """
    prepare_context = RunnablePassthrough.assign(
        context = itemgetter("question") | retriever | format_docs
    )

    retrieval_chain = (
        prepare_context
        | prompt_template
        | llm
        | StrOutputParser()
    )

    return retrieval_chain

if __name__ == "__main__":
    #Query
    query = "What is GPT-6.3 Astra?"

    # ====================================
    # Option 0: Raw invocation without RAG
    # ====================================
    print("\n" + "="*70)
    print("IMPLEMENTATION 0: Raw LLM Invocation (No RAG)")
    print("="*70)
    result_raw = llm.invoke([HumanMessage(content=query)])
    print("\nAnswer:")
    print(result_raw.content)


    # =========================================
    # Option 1: Use implementation WITHOUT LCEL
    # =========================================
    print("\n" + "="*70)
    print("IMPLEMENTATION 1: Without LCEL")
    print("="*70)
    result_without_lcel = retrieval_chain__without_langchain_expression_language(query=query)
    print("\nAnswer:")
    print(result_without_lcel.content)


    # ========================================================
    # Option 2: Use implementation WITH LCEL (Better Approach)
    # ========================================================
    print("\n" + "="*70)
    print("IMPLEMENTATION 2: With LCEL - Better Approach")
    print("="*70)
    print("Why LCEL is better:")
    print("- More concise and declarative.")
    print("- Built-in Stream: chain.stream()")
    print("- Built-in async: chain.ainvoke()")
    print("- Easy to compose with other chains.")
    print("- Better for production use.")
    print("="*70)

    chain_with_lcel = retrieval_chain_with_langchain_expression_language()
    result_with_lcel = chain_with_lcel.invoke({"question": query})
    print("\nAnswer:")
    print(result_with_lcel)