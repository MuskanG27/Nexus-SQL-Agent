from typing import Literal
from langgraph.graph import StateGraph, END
from state import AgentState
from node import generate_sql_node, execute_mcp_tool_node, heal_query_node


def should_continue(state: AgentState) -> Literal["retry", "success"]:
    """
    Evaluates the state to decide the next step in the self-healing loop.
    """
    # 1. If there's an error and we haven't hit the limit, retry
    if state.get("error_log") and state.get("retry_count", 0) < 3:
        print(f"--- ATTEMPT {state['retry_count'] + 1} FAILED. HEALING... ---")
        return "retry"

    # 2. If no error (or max retries reached), finish
    print("--- QUERY SUCCESSFUL OR MAX RETRIES REACHED. ENDING. ---")
    return "success"


def build_nexus_graph():
    # Initialize the graph with your state
    workflow = StateGraph(AgentState)

    # Define the nodes
    workflow.add_node("query_generator", generate_sql_node)
    workflow.add_node("execute_query", execute_mcp_tool_node)
    workflow.add_node("error_analyzer", heal_query_node)

    # Define the edges (The 'Roadmap')
    workflow.set_entry_point("query_generator")
    workflow.add_edge("query_generator", "execute_query")

    # Connect the traffic controller
    workflow.add_conditional_edges(
        "execute_query",
        should_continue,
        {
            "retry": "error_analyzer",
            "success": END
        }
    )

    # After healing, go back to try the query again
    workflow.add_edge("error_analyzer", "query_generator")

    return workflow.compile()