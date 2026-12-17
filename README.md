# MCP Calendar Server — DaniNextLabs DNL-003

The calendar tools from [first-ai-agent](https://github.com/daninextlabs/first-ai-agent) (DNL-002), moved out of the agent and into an **MCP server**.
Now any app that speaks the Model Context Protocol can discover and call them.

It's the demo from the video **DNL-003 · MCP Explained: Connecting AI to the Real World** on [@DaniNextLabs](https://www.youtube.com/@DaniNextLabs).

## What's inside `server.py`
| Piece | What it does |
|---|---|
| `MCPServer("calendar")` | creates the server |
| `@mcp.tool()` | turns a Python function into an MCP tool; the docstring becomes the tool's description |
| `read_calendar(person)` | returns one person's open slots (fake data, same as DNL-002) |
| `send_invite(time_slot, attendees)` | sends a (fake) invite |
| `ToolError` | an expected failure: the message goes back to the model instead of a crash |
| `mcp.run()` | serves the tools over stdio |

No API key, no account, and no cost: the server doesn't call any AI model. The app that connects to it does.

## Try it with the MCP Inspector (free)

**You need:** Python 3.10 or newer, and Node.js (the Inspector runs with `npx`).

**Option A, with uv** (one command, nothing to install by hand):
```bash
uv run --with "mcp[cli]>=2.3,<3" mcp dev server.py
```

**Option B, with pip:**
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
mcp dev server.py
```

The Inspector opens in your browser. Then:
1. Click **Connect**.
2. Open the **Tools** tab and click **List Tools**: you'll see `read_calendar` and `send_invite`, with their descriptions and inputs. That's exactly what an AI model sees.
3. Pick `read_calendar`, type `Ana`, and click **Run Tool**.
4. Try `Bob`: you get a clean error message ("No calendar found for Bob."), not a crash.

## Connect it to an AI app
Most MCP apps start a local server from a small config entry like this (the exact file depends on the app; check its docs):
```json
{
  "mcpServers": {
    "calendar": {
      "command": "uv",
      "args": ["run", "--with", "mcp[cli]>=2.3,<3", "mcp", "run", "/full/path/to/server.py"]
    }
  }
}
```

## Safety
An MCP server runs on your machine with your permissions. Install only servers you trust, give them the least access they need, and keep human approval for actions that can't be undone, like `send_invite`.

## Watch the series
1. [DNL-001 · AI Agents: How They Actually Work](https://www.youtube.com/watch?v=tItYfrilU8g)
2. [DNL-002 · Build Your First AI Agent](https://youtu.be/XNAgT0GuXsg) · code: [first-ai-agent](https://github.com/daninextlabs/first-ai-agent)
3. DNL-003 · MCP Explained (premieres Jan 7, 2027)

## License
MIT: use it, change it, learn from it. See [LICENSE](LICENSE).
