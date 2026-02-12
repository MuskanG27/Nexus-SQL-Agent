# NexusMCP: Self-Healing Agentic SQL Analyst

NexusMCP is a sophisticated SQL agent built with **LangGraph** and **Google's Model Context Protocol (MCP)**. It translates natural language into complex SQL (including Joins and Window Functions) and features a **Self-Healing loop** to autonomously correct syntax and schema errors.


## 🚀 Key Features
- **Self-Healing Architecture**: Uses a feedback loop to analyze database errors and regenerate corrected SQL.
- **MCP Integration**: Decouples data tools from the agent using FastMCP for secure, standardized database access.
- **Complex Query Support**: Handles Multi-table Joins, CTEs, and Window Functions.
- **Local-First AI**: Powered by **Ollama (Llama 3.1)** for privacy and performance.

## 🛠️ Setup
1. **Install Dependencies**: `pip install -r requirements.txt`
2. **Setup Database**: `python setup_db.py`
3. **Run MCP Server**: `python mcp_server.py`
4. **Run Agent**: `python main.py`