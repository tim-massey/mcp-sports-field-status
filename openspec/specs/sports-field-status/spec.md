# sports-field-status Specification

## Purpose

TBD - added by change add-fastapi-mcp-server. Provides sports field status/availability lookups, exposed as both a FastAPI HTTP endpoint and an MCP tool generated from that endpoint, backed by a normalized view of the council's field status API.

## Requirements

### Requirement: MCP Field Status Lookup Tool
The system SHALL expose an MCP tool that returns sports field status/availability data, filterable by park name.

#### Scenario: Lookup by park name
- **WHEN** an MCP client calls the field status tool with a `parkName` filter matching a known park
- **THEN** the tool returns the normalized status of the fields at that park

#### Scenario: Lookup with no matching park
- **WHEN** an MCP client calls the field status tool with a `parkName` filter that matches no park
- **THEN** the tool returns an empty result rather than an error

### Requirement: FastAPI Endpoint Backing the MCP Tool
The system SHALL expose field status lookup as a FastAPI HTTP route, and the MCP tool surface SHALL be generated from that route rather than defined separately.

#### Scenario: Direct HTTP call to the endpoint
- **WHEN** a client sends an HTTP request to the field status endpoint with a `parkName` filter
- **THEN** the FastAPI app returns the same normalized field status data available through the MCP tool

### Requirement: Council API Session Handling
The system SHALL acquire its own session with the council website rather than relying on a hardcoded, pre-captured cookie, and SHALL re-acquire the session automatically when a request fails due to an expired or invalid session.

#### Scenario: Fresh session acquired on first request
- **WHEN** the server makes its first request to the council API since startup
- **THEN** it first establishes a session with the council site and uses the resulting cookies for the request

#### Scenario: Session refreshed after expiry
- **WHEN** a request to the council API fails because the current session is expired or invalid
- **THEN** the system re-acquires a new session and retries the request once before returning an error

### Requirement: Normalized Field Status Response
The system SHALL normalize the council's raw `fieldTable` response into a documented, stable schema before returning it to MCP or HTTP clients.

#### Scenario: Raw response normalized
- **WHEN** the council API returns field data in its raw JSON shape
- **THEN** the system maps it into the documented normalized schema (including at minimum field name, park name, and status) before returning it to the caller

### Requirement: Upstream Error Handling
The system SHALL return a clear, structured error to the caller when the council API is unavailable or returns a response that cannot be normalized, instead of propagating a raw exception or traceback.

#### Scenario: Council API unavailable
- **WHEN** the council API does not respond or returns a non-success HTTP status after a session refresh retry
- **THEN** the system returns a structured error indicating the upstream service is unavailable

#### Scenario: Unexpected response shape
- **WHEN** the council API returns a response missing fields the normalization step requires
- **THEN** the system returns a structured error indicating the response could not be parsed, without crashing the server
