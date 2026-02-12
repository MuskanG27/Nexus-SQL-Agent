from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.prompts import ChatPromptTemplate
from mcp_server import query_sales_db  # Import your tool logic directly
from langchain_ollama import ChatOllama

# Initialize the model directly in the node file
llm = ChatOllama(model="llama3.1", temperature=0)


def generate_sql_node(state):
    # Updated prompt to include the new multi-table schema
    prompt = ChatPromptTemplate.from_messages([
        ("system", """Expert SQL analyst. Use the following schema:
        - sales: [id, product, amount, region, date]
        - product_info: [product_name, category, unit_cost]

        Guidelines:
        1. For profit, use: (amount - unit_cost).
        2. Use Window Functions (RANK, ROW_NUMBER) for ranking tasks.
        3. Output raw SQL only."""),
        ("placeholder", "{messages}")
    ])
    # Ensure we pass the 'messages' from state to the chain
    response = (prompt | llm).invoke({"messages": state["messages"]})
    return {"current_query": response.content.strip(), "messages": [response]}


def execute_mcp_tool_node(state):
    query = state["current_query"]
    result = query_sales_db(query)

    if "Error:" in result:
        return {"error_log": result}

    # We wrap the result in a ToolMessage so the 'Healer' or 'Summarizer'
    # knows this is data from the database
    return {"messages": [ToolMessage(content=result, tool_call_id="sql_call")]}


def heal_query_node(state):
    # Enhanced healing prompt with full schema context
    error = state["error_log"]
    retry = state.get("retry_count", 0) + 1

    correction_instruction = (
        f"Fix this SQL error: {error}.\n"
        "Tables available:\n"
        "- sales: [id, product, amount, region, date]\n"
        "- product_info: [product_name, category, unit_cost]"
    )

    msg = HumanMessage(content=correction_instruction)
    return {"messages": [msg], "retry_count": retry, "error_log": ""}