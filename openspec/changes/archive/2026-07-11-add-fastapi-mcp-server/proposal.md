## Why

There is currently only a throwaway script (`call_api.py`) that calls Canterbury-Bankstown City Council's internal sports field availability API with hardcoded headers and a hardcoded, expiring session cookie. To let AI assistants query real-time sports field status (e.g. "is Beaman Park field 1 available Saturday?"), this needs to become a proper MCP server that other tools can connect to, with a maintainable client for the council API instead of a copy-pasted browser request.

## What Changes

- Add a FastAPI-based MCP server (`field-status-mcp`) that exposes sports field data as MCP tools.
- Add a council API client module that wraps the fieldTable endpoint call (headers, payload, JSON parsing), replacing the ad hoc `call_api.py` script.
- Add an MCP tool to look up field status/availability, filterable by park name (and ward/suburb per the existing `filterCriteria` payload).
- Normalize the council's raw JSON response into a simpler structure (field name, status, date/time) for MCP consumers.
- Handle the council session/cookie lifecycle: the current script relies on a hardcoded `JSESSIONID`/`ARRAffinity` cookie pair that will expire; the client needs to establish or refresh a session rather than hardcoding captured cookies.
- Update `pyproject.toml` with the new dependencies (FastAPI, an MCP server SDK, an ASGI server, HTTP client).

## Capabilities

### New Capabilities
- `sports-field-status`: expose Canterbury-Bankstown council sports field availability data as MCP tools served over a FastAPI-based MCP server, including the council API client that fetches and normalizes the data.

### Modified Capabilities
None — this is a new project with no existing specs.

## Impact

- New/changed code: `main.py` (FastAPI + MCP server entrypoint), new module(s) for the council API client (replacing `call_api.py`), new MCP tool definitions.
- Dependencies: adds `fastapi`, an MCP server SDK, an ASGI server (e.g. `uvicorn`), and an HTTP client (keep `requests` or move to `httpx`).
- External dependency: Canterbury-Bankstown City Council's public field availability site (`fieldav-public.cbcity.nsw.gov.au`), an undocumented/unofficial API that may change without notice.
