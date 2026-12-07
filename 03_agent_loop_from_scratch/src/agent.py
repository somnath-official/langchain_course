from langsmith import traceable
from tools import tool_dictionary
from llm import llm_with_tools
from langchain.messages import SystemMessage, HumanMessage, ToolMessage

MAX_EXECUTIONS = 10
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are a helpful shopping assistant. "
        "STRICT RULES - you must follow these steps exactly:\n"
        "Never assume any data. "
        "1. First use the get_current_user tool to determine the current user tier. NEVER guess the user tier. "
        "2. Once the user tier is read, use the get_product_by_name tool to get the product price. NEVER guess or assume any product price. "
        "3. Once the product price and user tier is read, then use apply_discount_by_tier tool to calculate discounted price. NEVER guess the product discount."
    )
)

@traceable(name="Langchain REACT loop")
def run_agent(question: str):
    print(f"Question: {question}")
    print("=" * 65)

    messages = [SYSTEM_MESSAGE, HumanMessage(content=question)]

    for iteration in range(1, MAX_EXECUTIONS + 1):
        print(f"\n--- Iteration {iteration} ---")
        
        ai_message = llm_with_tools.invoke(messages)
        tool_calls = ai_message.tool_calls

        if not tool_calls:
            ai_content = ai_message.content
            print(f"\nFinal Answer: {ai_content}")
            return ai_content

        for selected_tool in tool_calls:
            tool_name = selected_tool.get("name")
            tool_arguments = selected_tool.get("args")
            tool_call_id = selected_tool.get("id")

            print(f"    [Tool Selected]: {tool_name} with args: {tool_arguments}")

            tool_function = tool_dictionary.get(tool_name)

            if tool_function is None:
                raise ValueError(f"Tool: {tool_name} not found.")

            observation = tool_function.invoke(tool_arguments)
            print(f"    [Tool Result]: {observation}")

            messages.append(ai_message)
            messages.append(ToolMessage(content=str(observation), tool_call_id=tool_call_id))
        

    print(f"Error: Max iterations reached without a final answer.")
    return None