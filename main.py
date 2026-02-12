from nexus_graph import build_nexus_graph
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, ToolMessage, AIMessage

# 1. Initialize the LLM (Ensure Ollama is running Llama 3)
llm = ChatOllama(model="llama3.1", temperature=0)

# 2. Compile the Graph
app = build_nexus_graph()


def run_nexus():
    print("--- NEXUS-MCP SELF-HEALING SQL AGENT ---")

    # We ask a question that uses the word 'zone' instead of 'region'
    # This will force a 'Database Error' and trigger the healing node
    user_input = "Rank the product categories by their total profit in the North region."

    initial_state = {
        "messages": [HumanMessage(content=user_input)],
        "retry_count": 0,
        "current_query": "",
        "error_log": ""
    }

    # Stream the steps so you can see the 'Healing' happen in real-time
    for event in app.stream(initial_state):
        for node, state in event.items():
            print(f"\n[Node: {node}]")

            # Show the SQL being written
            if 'current_query' in state and state['current_query']:
                print(f"Proposed SQL: {state['current_query']}")

            # Show the actual data results from the database
            if 'messages' in state:
                last_msg = state['messages'][-1]
                if isinstance(last_msg, ToolMessage):
                    print(f"Data Results: {last_msg.content}")


if __name__ == "__main__":
    run_nexus()