import os
from typing import Any

import httpx
from fastmcp import FastMCP

mcp = FastMCP(
    "Chennai Region Events and Places",
    instructions=(
        "Look up sample events and shows, or sample restaurants and cafes, "
        "in Chennai, Pondicherry, and Bangalore."
    ),
)

API_BASE_URL = os.environ.get(
    "CITY_API_BASE_URL",
    "http://127.0.0.1:8000",
).rstrip("/")


async def fetch_city_data(endpoint: str, city: str) -> dict[str, Any]:
    url = f"{API_BASE_URL}{endpoint}"
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, params={"city": city})
    except httpx.RequestError as exc:
        raise RuntimeError(
            f"Could not reach the City API at {API_BASE_URL}. "
            "Start the API and check CITY_API_BASE_URL."
        ) from exc

    if response.is_error:
        raise RuntimeError(
            f"City API returned HTTP {response.status_code}: {response.text}"
        )
    return response.json()


@mcp.tool
async def get_city_events(city: str) -> dict[str, Any]:
    """Get sample events and shows for Chennai, Pondicherry, or Bangalore."""
    return await fetch_city_data("/api/events", city)


@mcp.tool
async def get_city_restaurants_and_cafes(city: str) -> dict[str, Any]:
    """Get sample restaurant and cafe listings for a supported city."""
    return await fetch_city_data("/api/places", city)


if __name__ == "__main__":
    mcp.run()
