# mcp-sports-field-status

FastAPI-based MCP server exposing sports field status/availability from
Canterbury-Bankstown City Council's public field availability site.

## Running

```bash
uv run python main.py
```

This starts the server at `http://0.0.0.0:8000`.

## Calling the field status endpoint directly

```bash
curl "http://localhost:8000/fields/status?park_name=beaman"
```

Optional query parameters: `park_name`, `ward_filter`, `suburb_filter`.

## Using the MCP tool

The server exposes an MCP endpoint at `http://localhost:8000/mcp`
(streamable HTTP transport) with a single tool, `get_field_status`, which
takes the same `park_name` / `ward_filter` / `suburb_filter` filters and
returns normalized field status data. Point any MCP client at that URL to
use it.

Use to establish if fields are open or closed for use based on latest council data. Can answer questions like "Is training on tonight?"
