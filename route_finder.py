
"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12
route_finder.py

Author: Lea C. Valdez
"""

from path_finder import find_paths
from rides import split_path_into_rides
from fare import calculate_path_fare_and_breakdown
from settings import GROUP_SEED, get_group_settings
from trip_history import save_trip_search

# Author: Lea C. Valdez
def get_trip_details(network):
    """Ask the user for a valid origin and destination.

    Parameters:
        network: Dictionary containing jeepney stops and
            their route connections.

    Returns:
        A tuple containing the valid origin and destination.
    """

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

# Author: Lea C. Valdez
def get_passenger_type():
    """Ask the user to select a passenger type.

    Parameters:
        None.

    Returns:
        A tuple containing the passenger type and a Boolean
        value indicating eligibility for a fare discount.
    """

    print("\n===== PASSENGER TYPE =====")
    print("1. Regular")
    print("2. Student")
    print("3. Senior Citizen")
    print("4. PWD")

    while True:
        choice = input("Select passenger type (1-4): ").strip()

        if choice == "1":
            return "Regular", False
        elif choice == "2":
            return "Student", True
        elif choice == "3":
            return "Senior Citizen", True
        elif choice == "4":
            return "PWD", True
        else:
            print("Invalid choice. Please select from 1 to 4.")

# Author: Lea C. Valdez
def get_total_distance(path):
    """Calculate the total distance of a path.

    Parameters:
        path: List of route segment dictionaries.

    Returns:
        Total distance of the path in kilometers.
    """

    total_distance = 0

    for connection in path:
        total_distance += connection["distance_km"]

    return total_distance

# Author: Lea C. Valdez
def get_route_distance(route):
    """Get the total distance of a processed route.

    Parameters:
        route: Dictionary containing the processed route details.

    Returns:
        Total distance of the route in kilometers.
    """

    return route["total_distance"]

# Author: Lea C. Valdez
def rank_routes(routes, sort_choice):
    """Rank routes based on the user's selected preference.

    Parameters:
        routes: List of processed route dictionaries.
        sort_choice: String representing the sorting preference.
            "1" for cheapest fare, "2" for shortest distance,
            and "3" for fewest transfers.

    Returns:
        A list of routes sorted according to the selected
        preference, with additional criteria used to break ties.
        Returns the original list if the choice is invalid.
    """

    if sort_choice == "1":
        return sorted(
            routes,
            key=lambda route: (
                route["total_fare"],
                route["total_distance"],
                route["transfers"]
            )
        )

    elif sort_choice == "2":
        return sorted(
            routes,
            key=lambda route: (
                route["total_distance"],
                route["total_fare"],
                route["transfers"]
            )
        )

    elif sort_choice == "3":
        return sorted(
            routes,
            key=lambda route: (
                route["transfers"],
                route["total_distance"],
                route["total_fare"]
            )
        )

    return routes

# Author: Lea C. Valdez
def process_routes(paths, is_discounted, settings):
    """Process each path and calculate its rides, transfers, and fare.

    Parameters:
        paths: List of possible paths returned by the path finder.
        is_discounted: Boolean value indicating whether the
            passenger is eligible for a fare discount.
        settings: Group settings used for fare calculation.

    Returns:
        A list of processed route dictionaries containing the
        path, rides, transfers, total distance, total fare,
        and fare breakdown. Paths with processing or fare
        calculation errors are skipped.
    """

    processed_routes = []

    for path in paths:
        ride_details = split_path_into_rides(path)

        if "error" in ride_details:
            print("Error processing route:", ride_details["error"])
            continue

        rides = ride_details["rides"]
        transfers = ride_details["transfers"]
        ride_distances = ride_details["ride_distances"]

        fare_details = calculate_path_fare_and_breakdown(
            ride_distances,
            is_discounted,
            settings
        )

        if fare_details["total_fare"] == -1:
            print("Error calculating route fare.")
            continue

        route = {
            "path": path,
            "rides": rides,
            "transfers": transfers,
            "total_distance": get_total_distance(path),
            "total_fare": fare_details["total_fare"],
            "fare_breakdown": fare_details["breakdown"]
        }

        processed_routes.append(route)

    return processed_routes

# Author: Lea C. Valdez
def get_sort_choice():
    """Ask the user how they want the routes ranked.

    Parameters:
        None.

    Returns:
        A string representing the user's sorting preference.
        "1" for cheapest fare, "2" for shortest distance,
        and "3" for fewest transfers.
    """

    print("\n===== SORT ROUTES =====")
    print("1. Cheapest Fare")
    print("2. Shortest Distance")
    print("3. Fewest Transfers")

    while True:
        choice = input("Choose sorting preference (1-3): ").strip()

        if choice in ["1", "2", "3"]:
            return choice

        print("Invalid choice. Please select from 1 to 3.")


# Author: Lea C. Valdez
def display_top_routes(routes):
    """Display the three highest-ranked routes with their details.

    Parameters:
        routes: List of processed routes ranked according
            to the user's sorting preference.

    Returns:
        None. Displays up to three routes with their total
        distance, number of rides, transfers, total fare,
        and ride details.
    """

    if not routes:
        print("\nNo route found.")
        return

    top_routes = routes[:3]

    print("\n===== TOP 3 ROUTES =====")

    for route_number, route in enumerate(top_routes, start=1):
        print(f"\nRoute {route_number}")
        print(f"Total Distance: {route['total_distance']:.1f} km")
        print(f"Number of Rides: {len(route['rides'])}")
        print(f"Number of Transfers: {route['transfers']}")
        print(f"Total Fare: PHP {route['total_fare']:.2f}")

        print("Route Details:")

        for ride in route["rides"]:
            print(
                f"{ride['start_stop']} -> "
                f"{ride['end_stop']} "
                f"({ride['route_name']}) "
                f"- {ride['distance_km']:.1f} km"
            )


# Author: Lea C. Valdez
def select_route(routes):
    """Ask the user to select a route or skip the selection.

    Parameters:
        routes: List of processed and ranked route dictionaries.

    Returns:
        A dictionary containing the selected route details.
        Returns None if no route is available or if the
        user chooses to skip the selection.
    """
    top_routes = routes[:3]

    if not top_routes:
        return None

    print("\n===== SELECT A ROUTE =====")
    print("0. Skip route selection")

    while True:
        choice = input(
            f"Select a route (0-{len(top_routes)}): "
        ).strip()

        if choice == "0":
            print("Route selection skipped.")
            return None

        if choice in [str(number) for number in range(1, len(top_routes) + 1)]:
            route_number = int(choice)
            return top_routes[route_number - 1]

        print("Invalid choice. Please select an available route or enter 0 to skip.")


# Author: Lea C. Valdez
def display_fare_breakdown(route):
    """Display the fare breakdown of the selected route.

    Parameters:
        route: Dictionary containing the selected route details,
            including its fare breakdown and total fare.

    Returns:
        None. Displays the fare breakdown and total fare
        of the selected route.
    """

    print("\n===== FARE BREAKDOWN =====")

    for item in route["fare_breakdown"]:
        print(item)

    print(f"\nTotal Fare: PHP {route['total_fare']:.2f}")

# Author: Lea C. Valdez
def run_route_finder(network):
    """Run the complete Find a Route workflow.

    Parameters:
        network: Dictionary containing jeepney stops and
            their route connections.

    Returns:
        A dictionary containing the origin, destination,
        passenger type, selected path, rides, transfers,
        total distance, total fare, fare breakdown, and
        trip history saving status.

        Returns None if no route is found, no route can be
        processed, or the user skips route selection.
    """

    origin, destination = get_trip_details(network)

    paths = find_paths(origin, destination, network, [], [])

    if not paths:
        print("\nNo available route between these stops.")
        return None

    passenger_type, is_discounted = get_passenger_type()

    settings = get_group_settings(GROUP_SEED)

    routes = process_routes(paths, is_discounted, settings)

    if not routes:
        print("\nUnable to process the available routes.")
        return None

    sort_choice = get_sort_choice()
    ranked_routes = rank_routes(routes, sort_choice)

    display_top_routes(ranked_routes)

    selected_route = select_route(ranked_routes)

    if selected_route is None:
        return None

    display_fare_breakdown(selected_route)

    history_saved = False

    try:
        history_saved = save_trip_search(
            origin,
            destination,
            selected_route["path"],
            selected_route["total_fare"]
        )
    except OSError as error:
        print("Unable to save trip history:", error)

    return {
        "origin": origin,
        "destination": destination,
        "passenger_type": passenger_type,
        "selected_path": selected_route["path"],
        "rides": selected_route["rides"],
        "transfers": selected_route["transfers"],
        "total_distance": selected_route["total_distance"],
        "total_fare": selected_route["total_fare"],
        "fare_breakdown": selected_route["fare_breakdown"],
        "history_saved": history_saved
    }
