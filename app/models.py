from pydantic import BaseModel, ValidationError

# Observed shape of a single entry in the council's raw `fieldTable` response
# `data` array (captured against the live API, park "beaman"):
#
# {
#   "id": 13,
#   "parkName": "BEAMAN PARK",
#   "fieldName": "Beaman Field 1",
#   "status": "OPEN",
#   "marker": "large_green",
#   "latitude": -33.915204,
#   "longitude": 151.135929,
#   "suburb": "EARLWOOD",
#   "ward": "CANTERBURY",
#   "lastUpdated": "2026-07-10T04:32:06.907+0000"
# }
#
# The top-level response also includes page/pageLength/totalData/totalFiltered,
# filterCriteria, filterData, and distanceCriteria, none of which are needed
# for the normalized field status the MCP tool returns.


class RawFieldEntry(BaseModel):
    id: int
    parkName: str
    fieldName: str
    status: str
    suburb: str
    ward: str
    lastUpdated: str


class FieldStatus(BaseModel):
    field_name: str
    park_name: str
    status: str
    suburb: str
    ward: str
    last_updated: str


class FieldTableParseError(Exception):
    """Raised when the council's raw fieldTable response is missing expected fields."""


def normalize_field_table(raw_response: dict) -> list[FieldStatus]:
    try:
        entries = raw_response["data"]
        raw_fields = [RawFieldEntry.model_validate(entry) for entry in entries]
    except (KeyError, TypeError, ValidationError) as exc:
        raise FieldTableParseError(
            "Council fieldTable response is missing expected fields"
        ) from exc

    return [
        FieldStatus(
            field_name=raw.fieldName,
            park_name=raw.parkName,
            status=raw.status,
            suburb=raw.suburb,
            ward=raw.ward,
            last_updated=raw.lastUpdated,
        )
        for raw in raw_fields
    ]
