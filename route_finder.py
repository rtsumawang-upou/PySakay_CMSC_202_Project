
"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12
route_finder.py


"""


def get_trip_details(network):
    """Ask the user for a valid origin and destination."""

    print("\n===== FIND A ROUTE =====")

    while True:
        origin = input("Enter origin: ").strip()

        if not origin:
            print("Origin cannot be empty.")

        elif origin not in network:
            print("Invalid origin. Please enter an existing stop.")

        else:
            break

    while True:
        destination = input("Enter destination: ").strip()

        if not destination:
            print("Destination cannot be empty.")

        elif destination not in network:
            print("Invalid destination. Please enter an existing stop.")

        elif destination == origin:
            print("Origin and destination must be different.")

        else:
            break

    return origin, destination


def get_total_distance(path):
    """Calculate the total distance of a path."""

    total_distance = 0

    for connection in path:
        total_distance += connection["distance_km"]

    return total_distance


def rank_routes(paths):
    """Rank routes from shortest to longest."""

    ranked_routes = sorted(
        paths,
        key=get_total_distance
    )

    return ranked_routes


def display_top_routes(paths):
    """Display the three shortest available routes."""

    if not paths:
        print("No route found.")
        return

    top_routes = paths[:3]

    print("\n===== TOP 3 ROUTES =====")

    for route_number, path in enumerate(top_routes, start=1):
        total_distance = get_total_distance(path)

        print(f"\nRoute {route_number}")
        print(f"Total Distance: {total_distance:.1f} km")

        for connection in path:
            print(
                f"{connection['from_stop']} -> "
                f"{connection['to_stop']} "
                f"({connection['route_name']})"
            )


