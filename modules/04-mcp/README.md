# Model Context Protocol (MCP)

The whole MCP module in one place. Earlier copies of these files in the weekend folders were removed; this folder holds the latest version of each.

| Path | What it is |
|---|---|
| [`slides/`](slides/) | Complete-MCP, MCP-Lifecycle (and the updated version), MCP-Primitives, MCP-Server, MCP-Client and AI-Updater-Project PDFs |
| [`p2_MCP_Architecture.ipynb`](p2_MCP_Architecture.ipynb), [`v4a_primitives_notebook.ipynb`](v4a_primitives_notebook.ipynb) | Architecture and primitives notebooks |
| [`mcp-warmup/`](mcp-warmup/) | First warm-up server, then primitives and auth (`server.py`, `mcp_server_with_primitives.py`, `server_with_auth.py`) |
| [`mcp_wiretap.py`](mcp_wiretap.py), [`wiretap-live.log`](wiretap-live.log) | Relay that logs every JSON-RPC message between host and server, and a sample log |
| [`first-mcp-server/`](first-mcp-server/), [`MCP-Precoded/`](MCP-Precoded/) | The RecipeBox server, low-level and FastMCP versions |
| [`timetrack-project/`](timetrack-project/) | Time Tracker: [`timetrack-server/`](timetrack-project/timetrack-server/) (FastAPI + MCP, deployable) and [`mcp-client/`](timetrack-project/mcp-client/) (clients, sampling, elicitation, progress) |
| [`claude_desktop_config.example.json`](claude_desktop_config.example.json) | How to register local servers in Claude Desktop; replace the `/path/to/` parts |
| [`Commands.txt`](Commands.txt) | Commands used in class |

Inspector for any server:

```bash
CLIENT_PORT=9999 npx @modelcontextprotocol/inspector python3 first-mcp-server/recipebox_fastmcp.py
```

## Classes in this module

<!-- BEGIN GENERATED: classes -->
| # | Date | Class |
|---|---|---|
| 16 | Sun 23 Aug 2026 | [MCP 1: Why MCP exists, host/client/server, first server](../../classes/2026-08-23-mcp-1-why-mcp-exists-host-client-server-first.md) |
| 17 | Sat 5 Sep 2026 | [MCP Primitives, Lifecycle and JSON-RPC](../../classes/2026-09-05-mcp-primitives-lifecycle-and-json-rpc.md) |
| 18 | Sun 6 Sep 2026 | [MCP capability negotiation, operation phase and AI news project](../../classes/2026-09-06-mcp-capability-negotiation-operation-phase-and.md) |
| 19 | Sat 12 Sep 2026 | [MCP shutdown, transports and first FastMCP server](../../classes/2026-09-12-mcp-shutdown-transports-and-first-fastmcp-server.md) |
| 20 | Sun 13 Sep 2026 | [MCP: Connecting Servers to Hosts, Time Tracker Project](../../classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) |
| 21 | Sat 19 Sep 2026 | [Deploying the TimeTrack MCP Server: Horizon and Vercel](../../classes/2026-09-19-deploying-the-timetrack-mcp-server-horizon-and.md) |
| 22 | Sun 20 Sep 2026 | [Legacy vs modern MCP, and building MCP clients](../../classes/2026-09-20-legacy-vs-modern-mcp-and-building-mcp-clients.md) |
<!-- END GENERATED: classes -->
