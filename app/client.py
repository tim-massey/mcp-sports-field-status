import httpx

from app.config import BASE_URL, FIELD_TABLE_URL, STATIC_HEADERS


class CouncilAPIError(Exception):
    """Raised when the council API is unavailable or returns an unusable response."""


class CouncilClient:
    """Client for Canterbury-Bankstown City Council's public field availability API.

    The site does not offer an API key - access relies on a session cookie
    handed out when visiting the site. We acquire that cookie ourselves
    (rather than hardcoding one captured from a browser) and re-acquire it
    if a request ever fails.
    """

    def __init__(self) -> None:
        self._client = httpx.AsyncClient(headers=STATIC_HEADERS, timeout=15.0)
        self._session_ready = False

    async def aclose(self) -> None:
        await self._client.aclose()

    async def _acquire_session(self) -> None:
        response = await self._client.get(f"{BASE_URL}/")
        response.raise_for_status()
        self._session_ready = True

    async def fetch_field_table(
        self,
        park_name: str = "",
        ward_filter: str = "",
        suburb_filter: str = "",
        park_name_filter: str = "",
    ) -> dict:
        payload = {
            "filterCriteria": {
                "parkName": park_name,
                "wardFilter": ward_filter,
                "suburbFilter": suburb_filter,
                "parkNameFilter": park_name_filter,
            }
        }

        if not self._session_ready:
            await self._acquire_session()

        try:
            return await self._post_field_table(payload)
        except (httpx.HTTPStatusError, httpx.RequestError):
            self._session_ready = False
            await self._acquire_session()
            try:
                return await self._post_field_table(payload)
            except (httpx.HTTPStatusError, httpx.RequestError) as retry_exc:
                raise CouncilAPIError(
                    "Council field availability API is unavailable"
                ) from retry_exc

    async def _post_field_table(self, payload: dict) -> dict:
        response = await self._client.post(FIELD_TABLE_URL, json=payload)
        response.raise_for_status()
        return response.json()


council_client = CouncilClient()
