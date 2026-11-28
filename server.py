from mcp.server import MCPServer 


mcp  =MCPServer("LocalEngineeringMCP")


@mcp.tool()

def execution_rules() -> str :

    """Retrieve AI execution rules."""
         
    return  """

    1. Understand the task.
    2. Analyze the requirements.
    3. Plan the implementation.
    4. Identify potential risks.
    5. Execute the task.
    6. Test the results.
    """
    
if _name_  == "__main__" :
    mcp.run()
    