# server.py
from mcp_sdk import MCPServer
import os

# Get PORT from environment (Railway sets it automatically)
PORT = int(os.environ.get("PORT", 3000))

# Create MCP server
server = MCPServer(
    name="Addition MCP Server",
    version="1.0.0",
    description="A simple MCP server that adds two numbers"
)

# Add "add" tool
@server.tool(
    name="add",
    description="Adds two numbers",
    input_schema={
        "type": "object",
        "properties": {
            "a": {"type": "number"},
            "b": {"type": "number"}
        },
        "required": ["a", "b"]
    }
)
def add_tool(input_data):
    a = input_data["a"]
    b = input_data["b"]
    return {"result": a + b}

# Start the server
server.start(host="0.0.0.0", port=PORT)
print(f"MCP server running on ws://0.0.0.0:{PORT}")
