"""DNL-003 · MCP Explained — the calendar tools from DNL-002, as an MCP server.

Any MCP app (an AI app, an agent, the MCP Inspector) can now discover and call these tools.
Try it:  uv run --with "mcp[cli]" mcp dev server.py
"""
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("calendar")

# Same fake calendars as DNL-002, so anyone can run this
CALENDARS = {
    "me": ["Mon 09:00", "Tue 10:00", "Wed 11:00", "Thu 15:30", "Fri 13:00"],
    "ana": ["Mon 09:00", "Tue 10:00", "Tue 14:00", "Wed 11:00", "Thu 15:30", "Fri 09:30"],
    "luis": ["Tue 10:00", "Wed 16:00", "Thu 15:30", "Fri 13:00"],
}


@mcp.tool()
def read_calendar(person: str) -> list[str]:
    """Return one person's open 30-minute slots for next week."""
    if person.lower() not in CALENDARS:
        raise ToolError(f"No calendar found for {person}.")  # the model reads this message
    return CALENDARS[person.lower()]


@mcp.tool()
def send_invite(time_slot: str, attendees: list[str]) -> str:
    """Send a meeting invite to the attendees for one time slot."""
    return f"Invite sent for {time_slot} to {', '.join(attendees)}"


if __name__ == "__main__":
    mcp.run()  # stdio: the app starts this script and talks to it over stdin/stdout
