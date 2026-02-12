from typing import TypedDict, List, Annotated
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    # 'messages' stores the conversation history
    messages: Annotated[List, add_messages]
    # 'current_query' stores the latest SQL attempt
    current_query: str
    # 'error_log' helps the agent learn from its mistakes
    error_log: str
    # 'retry_count' prevents infinite loops
    retry_count: int