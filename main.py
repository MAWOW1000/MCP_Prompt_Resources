from mcp.server.fastmcp import FastMCP

mcp = FastMCP('research-assistant')

@mcp.prompt()
def get_research_prompt(topic: str) -> str:
    return f"Provide a detailed research summary on the topic: {topic}"

if __name__ == "__main__":
    mcp.run()
