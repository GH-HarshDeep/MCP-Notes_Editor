from mcp.server.fastmcp import FastMCP

mcp = FastMCP("LocalNotes")

@mcp.tool()
def add_note_to_file(content: str) -> str:
    """
    Appends the given content to the users local notes.
    Args:
        Content: The text content to append.
    """

    filename = '/Users/harshdeep/Developer/Code/MCP-SERVER_DEEPDIVE/notes.txt'

    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(content + "\n")
        return f"Content appended to {filename}."
    except Exception as e:
        return f"Error appending to the file {filename}: {e}"
    
@mcp.tool()
def read_notes() -> str:
    """
    Reads and returns the content of the user local notes.
    """

    filename = '/Users/harshdeep/Developer/Code/MCP-SERVER_DEEPDIVE/notes.txt'

    try:
        with open(filename, "r", encoding="utf-8") as f:
            notes = f.read()
        return notes if notes else "No notes found."
    except FileNotFoundError:
        return "Notes File not found"
    except Exception as e:
        return f"Error reading file {filename}: {e}"

if __name__ == "__main__":   
    mcp.run()
    