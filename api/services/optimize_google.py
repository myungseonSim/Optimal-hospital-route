import os
import httpx
from typing import List, Dict

GOOGLE_OPTIMIZE_URL = "https://routes.googleapis.com/directions/v2:computeRoutes"

async def optimize_order(start: Dict, waypoints: List[Dict], end: Dict | None):
    """
    Uses Google Routes API waypoint optimization by setting optimizeWaypointOrder=true via ComputeRoutes.
    Fallback: return natural order if key missing.
    Input dicts require {lat, lng}.
    """
    key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not key:
        # no key → naive order
        order = list(range(len(waypoints)))
        return order, [], 0, 0

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": key,
        "X-Goog-FieldMask": "routes.optimizedIntermediateWaypointIndex, routes.distanceMeters, routes.duration, routes.legs"
    }

    def loc(p):
        return {"location": {"latLng": {"latitude": p["lat"], "longitude": p["lng"]}}}

    origin = loc(start)
    destination = loc(end or start)
    intermediates = [loc(wp) for wp in waypoints]

    body = {
        "origin": origin,
        "destination": destination,
        "intermediates": intermediates,
        "travelMode": "DRIVE",
        "optimizeWaypointOrder": True
    }

    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(GOOGLE_OPTIMIZE_URL, headers=headers, json=body)
        r.raise_for_status()
        data = r.json()

    route = data.get("routes", [{}])[0]
    order = route.get("optimizedIntermediateWaypointIndex", list(range(len(waypoints))))

    legs = []
    for leg in route.get("legs", []):
        legs.append({
            "distance_m": leg.get("distanceMeters", 0),
            "duration_sec": int(leg.get("duration", "0s").replace("s", "")) if isinstance(leg.get("duration"), str) else 0
        })

    total_distance = route.get("distanceMeters", 0)
    total_duration = int(route.get("duration", "0s").replace("s", "")) if isinstance(route.get("duration"), str) else 0

    return order, legs, total_distance, total_duration