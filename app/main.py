from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi_mcp import FastApiMCP

from app.client import CouncilAPIError, council_client
from app.models import FieldStatus, FieldTableParseError, normalize_field_table


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await council_client.aclose()


app = FastAPI(
    title="Field Status MCP",
    description="Sports field status/availability for Canterbury-Bankstown City Council",
    lifespan=lifespan,
)


@app.get("/fields/status", operation_id="get_field_status")
async def get_field_status(
    park_name: str = "",
    ward_filter: str = "",
    suburb_filter: str = "",
) -> list[FieldStatus]:
    """Look up sports field status/availability, optionally filtered by park name, ward, or suburb."""
    try:
        raw_response = await council_client.fetch_field_table(
            park_name=park_name,
            ward_filter=ward_filter,
            suburb_filter=suburb_filter,
        )
    except CouncilAPIError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    try:
        return normalize_field_table(raw_response)
    except FieldTableParseError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


mcp = FastApiMCP(app)
mcp.mount_http()
