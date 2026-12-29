from datetime import date
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(
    title="City Events and Places API",
    description=(
        "A sample API for events, shows, restaurants, and cafes in Chennai, "
        "Pondicherry, and Bangalore. The included listings are illustrative "
        "sample data, not live-verified recommendations."
    ),
    version="1.0.0",
)


class Event(BaseModel):
    id: str
    title: str
    kind: Literal["event", "show"]
    city: str
    venue: str
    date: date
    time: str
    description: str
    price: str


class EventsResponse(BaseModel):
    city: str
    count: int
    events: list[Event]


class Place(BaseModel):
    id: str
    name: str
    kind: Literal["restaurant", "cafe"]
    city: str
    area: str
    cuisine: str
    rating: float
    price_range: str
    description: str


class PlacesResponse(BaseModel):
    city: str
    count: int
    places: list[Place]


CITY_NAMES = {
    "chennai": "Chennai",
    "pondicherry": "Pondicherry",
    "puducherry": "Pondicherry",
    "bangalore": "Bangalore",
    "bengaluru": "Bangalore",
}

EVENTS: dict[str, list[Event]] = {
    "Chennai": [
        Event(
            id="chn-evt-001",
            title="Marina Sundown Music Fest",
            kind="event",
            city="Chennai",
            venue="Island Grounds",
            date=date(2027, 1, 16),
            time="17:00",
            description="An outdoor evening of independent music and local food.",
            price="From ₹499",
        ),
        Event(
            id="chn-show-001",
            title="The Great Chennai Comedy Show",
            kind="show",
            city="Chennai",
            venue="Sir Mutha Venkatasubba Rao Concert Hall",
            date=date(2027, 1, 23),
            time="19:30",
            description="A stand-up comedy line-up featuring emerging performers.",
            price="From ₹699",
        ),
    ],
    "Pondicherry": [
        Event(
            id="pon-evt-001",
            title="White Town Art Walk",
            kind="event",
            city="Pondicherry",
            venue="French Quarter",
            date=date(2027, 1, 17),
            time="16:00",
            description="A guided walk through galleries, murals, and heritage streets.",
            price="From ₹250",
        ),
        Event(
            id="pon-show-001",
            title="Seaside Stories: Live Theatre",
            kind="show",
            city="Pondicherry",
            venue="Auroville Open-Air Theatre",
            date=date(2027, 1, 24),
            time="18:30",
            description="An evening performance of short plays by local artists.",
            price="From ₹400",
        ),
    ],
    "Bangalore": [
        Event(
            id="blr-evt-001",
            title="Bengaluru Indie Sound Festival",
            kind="event",
            city="Bangalore",
            venue="Jayamahal Palace",
            date=date(2027, 1, 18),
            time="15:00",
            description="A day of live indie bands, food stalls, and art pop-ups.",
            price="From ₹799",
        ),
        Event(
            id="blr-show-001",
            title="Bangalore Improv Night",
            kind="show",
            city="Bangalore",
            venue="The Comedy Theatre, Indiranagar",
            date=date(2027, 1, 25),
            time="20:00",
            description="Unscripted comedy games and audience-inspired scenes.",
            price="From ₹500",
        ),
    ],
}

PLACES: dict[str, list[Place]] = {
    "Chennai": [
        Place(
            id="chn-place-001",
            name="Sundari Mess",
            kind="restaurant",
            city="Chennai",
            area="Mylapore",
            cuisine="South Indian",
            rating=4.4,
            price_range="₹₹",
            description="A sample listing for a casual Tamil meals and tiffin spot.",
        ),
        Place(
            id="chn-place-002",
            name="The Filter Room",
            kind="cafe",
            city="Chennai",
            area="Alwarpet",
            cuisine="Coffee and bakery",
            rating=4.3,
            price_range="₹₹",
            description="A sample listing for specialty coffee, filter coffee, and bakes.",
        ),
    ],
    "Pondicherry": [
        Place(
            id="pon-place-001",
            name="Rue de Coromandel Kitchen",
            kind="restaurant",
            city="Pondicherry",
            area="White Town",
            cuisine="French and coastal",
            rating=4.5,
            price_range="₹₹₹",
            description="A sample listing for a relaxed restaurant near the heritage quarter.",
        ),
        Place(
            id="pon-place-002",
            name="Harbourlight Cafe",
            kind="cafe",
            city="Pondicherry",
            area="Promenade",
            cuisine="Coffee and continental",
            rating=4.2,
            price_range="₹₹",
            description="A sample listing for coffee, light bites, and sea-side seating.",
        ),
    ],
    "Bangalore": [
        Place(
            id="blr-place-001",
            name="Namma Oota",
            kind="restaurant",
            city="Bangalore",
            area="Jayanagar",
            cuisine="Karnataka",
            rating=4.4,
            price_range="₹₹",
            description="A sample listing for regional meals and local specialties.",
        ),
        Place(
            id="blr-place-002",
            name="Cubbon Corner Cafe",
            kind="cafe",
            city="Bangalore",
            area="Vasanth Nagar",
            cuisine="Coffee and brunch",
            rating=4.3,
            price_range="₹₹",
            description="A sample listing for espresso, brunch, and freshly baked treats.",
        ),
    ],
}


def canonical_city(city: str) -> str:
    canonical = CITY_NAMES.get(city.strip().casefold())
    if canonical is None:
        supported = "Chennai, Pondicherry, Bangalore"
        raise HTTPException(
            status_code=404,
            detail=f"City not found. Supported cities: {supported}.",
        )
    return canonical


@app.get("/api/events", response_model=EventsResponse)
def get_events(
    city: str = Query(..., description="City name: Chennai, Pondicherry, or Bangalore"),
) -> EventsResponse:
    selected_city = canonical_city(city)
    events = EVENTS[selected_city]
    return EventsResponse(city=selected_city, count=len(events), events=events)


@app.get("/api/places", response_model=PlacesResponse)
def get_places(
    city: str = Query(..., description="City name: Chennai, Pondicherry, or Bangalore"),
) -> PlacesResponse:
    selected_city = canonical_city(city)
    places = PLACES[selected_city]
    return PlacesResponse(city=selected_city, count=len(places), places=places)
