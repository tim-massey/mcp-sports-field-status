## Context

Today the only working code is `call_api.py`, a script that POSTs to Canterbury-Bankstown City Council's undocumented `fieldTable` endpoint (`https://fieldav-public.cbcity.nsw.gov.au/api/fieldTable`) with a full set of browser-captured headers and a hardcoded `JSESSIONID`/`ARRAffinity` cookie pair. That cookie pair was captured from a real browser session and will expire, so the script will stop working without a way to (re)establish a session. The project (`field-status-mcp`) currently only depends on `requests` and has an empty `main.py` stub.

We need a long-running server, built with FastAPI, that exposes this data as MCP tools so an MCP client (e.g. Claude) can query sports field status/availability.

## Goals / Non-Goals

**Goals:**
- Serve sports field status/availability as MCP tool(s) over a FastAPI app.
- Replace hardcoded session cookies with a client that acquires/refreshes its own session against the council site.
- Normalize the council's raw JSON into a stable, documented shape for MCP consumers.
- Support filtering by park name at minimum (matching the existing `filterCriteria.parkName` field), with ward/suburb filters available since the payload already supports them.

**Non-Goals:**
- Supporting councils/sites other than Canterbury-Bankstown in this change.
- Booking or reserving fields — read-only status/availability only.
- Long-term caching/database persistence of field data; each tool call fetches live (or briefly cached) data.
- Authenticating MCP clients to this server (assume local/trusted use for now).

## Decisions

- **MCP integration approach**: Build a normal FastAPI app with REST endpoint(s) for field status, and mount MCP tool exposure over it using `fastapi-mcp` (auto-generates MCP tools from FastAPI routes) rather than hand-writing a separate MCP tool schema with the low-level `mcp` SDK. Rationale: keeps a single source of truth (the FastAPI route + Pydantic models) for both a normal HTTP API and the MCP surface, and matches the user's explicit ask for "MCP server using FastAPI". Alternative considered: `FastMCP`/`mcp.server.fastmcp` directly — rejected because it sidesteps FastAPI rather than using it.
- **HTTP client**: Use `httpx` (async) for the council API client instead of `requests`, so calls don't block the FastAPI event loop. `requests` in `call_api.py` is replaced, not kept.
- **Session handling**: On first use (or when a request fails with an auth/session error), the client performs a GET against the council site's base URL to obtain fresh cookies from `Set-Cookie`, then reuses those cookies for subsequent `POST /api/fieldTable` calls. The session is cached in memory for the life of the server process and re-acquired on failure, instead of relying on a cookie pasted from a browser.
- **Response normalization**: Define Pydantic models for the normalized field status shape (field name, park, status, date/time slot) and a mapping function from the council's raw `fieldTable` JSON into that shape. The exact raw shape needs confirming by running `call_api.py` (see Open Questions) before finalizing field names.
- **Config**: Council base URL and any static headers live in a small config module/constants, not hardcoded inline in the client, so they're easy to update if the council changes its site.

## Risks / Trade-offs

- [The council API is undocumented/unofficial and may change shape or block scripted access] → Isolate all raw-response parsing behind one mapping function so a shape change is a localized fix; log/raise a clear error if expected fields are missing.
- [Session acquisition via a plain GET may not actually yield a usable `JSESSIONID` if the site expects additional steps (e.g. JS-set cookies, CSRF token)] → Treat this as the main technical risk; validate by testing the GET-then-POST flow against the real site before finalizing the design (see Open Questions).
- [No caching means every MCP tool call hits the council site] → Acceptable for now given non-goal of persistence; can add short-TTL in-memory caching later if the council rate-limits.

## Migration Plan

- This is a net-new server in an early-stage project with no existing users/deployments, so no rollback/migration strategy beyond normal iterative development is needed.
- `call_api.py` is superseded by the new client module and can be deleted once the client is verified against the live site.

## Open Questions

- ~~What does a real `fieldTable` response look like?~~ **Resolved**: each entry has `id`, `parkName`, `fieldName`, `status` (e.g. `OPEN`/`CLOSED`), `marker`, `latitude`/`longitude`, `suburb`, `ward`, `lastUpdated`. There is no per-timeslot booking data — `status` is a live open/closed indicator per field, not a schedule. The normalized model reflects this (no date/time slot field).
- ~~Does a plain GET to the council base URL actually issue a fresh, usable session cookie?~~ **Resolved**: yes, a plain `GET /` against the council base URL is sufficient to establish a session usable for the `fieldTable` POST; no CSRF token or extra steps needed.
- Should the MCP tool require a `parkName` filter, or support listing all parks/fields when no filter is given? **Resolved as implemented**: no filter is required — an empty `parkName` returns all fields (matches the council API's own behavior when the filter is blank).
