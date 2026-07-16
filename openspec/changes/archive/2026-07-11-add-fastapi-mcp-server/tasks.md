## 1. Project Setup

- [x] 1.1 Add `fastapi`, `fastapi-mcp`, `uvicorn`, and `httpx` to `pyproject.toml` dependencies
- [x] 1.2 Remove the now-unused `requests` dependency once the client is migrated to `httpx`
- [x] 1.3 Create the package layout for the server (e.g. `app/` with `client.py`, `models.py`, `main.py`)

## 2. Council API Client

- [x] 2.1 Move the council base URL, static headers, and endpoint path from `call_api.py` into a config/constants module
- [x] 2.2 Implement session acquisition: an async function that GETs the council site base URL and captures the resulting cookies
- [x] 2.3 Implement the `fieldTable` POST call using `httpx`, sending the acquired session cookies and a `filterCriteria` payload (`parkName`, `wardFilter`, `suburbFilter`, `parkNameFilter`)
- [x] 2.4 Cache the acquired session in memory and reuse it across calls for the life of the process
- [x] 2.5 On a failed request (auth/session error), re-acquire a fresh session and retry the request once
- [x] 2.6 Verify the GET-then-POST session flow works against the live council site; capture a sample raw response for use in task 3.1

## 3. Response Normalization

- [x] 3.1 Inspect a real `fieldTable` response (captured in 2.6) and document its shape
- [x] 3.2 Define Pydantic models for the normalized field status (field name, park name, status; no date/time slot exists in the live data — see note below)
- [x] 3.3 Implement a mapping function from the raw council response to the normalized models
- [x] 3.4 Raise a clear, typed error from the mapping function when expected fields are missing

## 4. FastAPI Endpoint

- [x] 4.1 Implement a FastAPI route (e.g. `GET /fields/status`) that accepts `parkName` (and optional `wardFilter`/`suburbFilter`) query parameters
- [x] 4.2 Wire the route to the council client and normalization function, returning the normalized Pydantic model(s)
- [x] 4.3 Map upstream failures (council API unavailable, unparsable response) to structured HTTP error responses instead of raw exceptions

## 5. MCP Tool Exposure

- [x] 5.1 Mount `fastapi-mcp` on the FastAPI app so the field status route is exposed as an MCP tool
- [x] 5.2 Confirm the generated MCP tool's name, description, and parameters are clear enough for an MCP client to call correctly
- [x] 5.3 Manually test the MCP tool end-to-end with an MCP client (e.g. Claude) against a known park name

## 6. Cleanup

- [x] 6.1 Delete `call_api.py` once its logic is fully covered by the new client module
- [x] 6.2 Update `README.md` with instructions for running the server and calling the field status tool/endpoint
