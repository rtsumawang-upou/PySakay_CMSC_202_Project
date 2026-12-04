"""Ride grouping and transfer counting.

Segment keys (built by the path finder): from_stop, to_stop, route_name, distance_km.
Prepared by: Jessamaine H. Tangoan (Feature Programmer 3,2026-31198)
"""

import math

REQUIRED_KEYS = ("route_name", "from_stop", "to_stop", "distance_km")


def _error(message):
    return {"rides": [], "transfers": -1, "ride_distances": [], "error": message}

def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)

def _validate(path):
    """Return an error message, or None if the path is valid."""
    for seg in path:
        if not isinstance(seg, dict) or any(k not in seg for k in REQUIRED_KEYS):
            return "ERROR: Segment is missing required data."

        route = seg["route_name"]
        if not isinstance(route, str) or route.strip() == "":
            return "ERROR: Segment has no route name."

        dist = seg["distance_km"]
        if not _is_number(dist) or not math.isfinite(dist) or dist <= 0:
            return "ERROR: Invalid segment distance."
    return None


def _new_ride(seg):
    return {
        "route_name": seg["route_name"],
        "start_stop": seg["from_stop"],
        "end_stop": seg["to_stop"],
        "distance_km": seg["distance_km"],
        "segment_count": 1,
    }


def split_path_into_rides(path):
    """Group consecutive segments of the same route into rides.

    Returns {"rides": [...], "transfers": int, "ride_distances": [...]}.
    On invalid input, returns transfers = -1 and an "error" message.
    An empty path is not an error: it returns no rides and 0 transfers.
    """
    # 1. Validate input
    if not isinstance(path, list): 
        return _error("ERROR: Path must be a list.")

    if len(path) == 0:
        return {"rides": [], "transfers": 0, "ride_distances": []}

    problem = _validate(path)
    if problem:
        return _error(problem)

    # 2. Open the first ride
    rides = []
    current = _new_ride(path[0])

    # 3. Group the remaining segments
    for seg in path[1:]:
        if seg["route_name"] == current["route_name"]:
            current["distance_km"] += seg["distance_km"]
            current["end_stop"] = seg["to_stop"]
            current["segment_count"] += 1
        else:
            current["distance_km"] = round(current["distance_km"], 1)
            rides.append(current)
            current = _new_ride(seg)

    # 4. Save the last ride (still open after the loop)
    current["distance_km"] = round(current["distance_km"], 1)
    rides.append(current)

    # 5. Count transfers and return
    return {
        "rides": rides,
        "transfers": len(rides) - 1,
        "ride_distances": [r["distance_km"] for r in rides],
    }
