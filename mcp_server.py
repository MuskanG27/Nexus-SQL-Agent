from mcp.server.fastmcp import FastMCP
import sqlite3

# Initialize the MCP Server named "NexusData"
mcp = FastMCP("NexusData")


@mcp.tool()
def query_sales_db(sql_query: str) -> str:
    """
    Executes a SQL query against the local sales database.
    Returns the rows as a string or an error message if the query fails.
    """
    try:
        # Connect to the database we created in setup_db.py
        conn = sqlite3.connect("company_data.db")
        cursor = conn.cursor()

        cursor.execute(sql_query)
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return "Query executed successfully, but no data was found."
        return str(rows)

    except sqlite3.Error as e:
        # This error string is what triggers the 'Self-Healing' node
        return f"Database Error: {str(e)}"


if __name__ == "__main__":
    mcp.run()