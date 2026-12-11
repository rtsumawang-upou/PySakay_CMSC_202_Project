
"""
PySakay - Para Po! Jeepney Route Finder
Administrative Functions
CMSC 202 - Group 12
"""

import csv
import os
from decimal import Decimal, InvalidOperation


DATA_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Data")

STOPS_FILE = os.path.join(DATA_FOLDER, "stops.csv")
ROUTES_FILE = os.path.join(DATA_FOLDER, "routes.csv")


# ============================================================
# LOAD AND SAVE STOPS
# ============================================================

# Author: Kristel Hernandez
def load_stops():
    """Load stop names from stops.csv.

    Parameters:
        None.

    Returns:
        A list of nonempty stop names. Raises ValueError if the
        required column is missing.
    """

    with open(STOPS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None or "stop_name" not in reader.fieldnames:
            raise ValueError("stops.csv must contain a stop_name column.")

        return [
            row["stop_name"].strip()
            for row in reader
            if row["stop_name"] and row["stop_name"].strip()
        ]

# Author: Kristel Hernandez
def save_stops(stops):
    """Save updated stop names to stops.csv.

    Parameters:
        stops: List of stop names to save.

    Returns:
        None. Writes the stop names to stops.csv.
    """

    with open(STOPS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["stop_name"])

        for stop in stops:
            writer.writerow([stop])



# LOAD AND SAVE ROUTES
# Author: Kristel Hernandez
def load_routes():
    """Load route records from routes.csv.

    Parameters:
        None.

    Returns:
        A list of route dictionaries. Raises ValueError if
        any required column is missing.
    """

    required_columns = [
        "route_name",
        "stop_a",
        "stop_b",
        "distance_km"
    ]

    with open(ROUTES_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if (
            reader.fieldnames is None
            or not all(column in reader.fieldnames for column in required_columns)
        ):
            raise ValueError(
                "routes.csv must contain route_name, stop_a, "
                "stop_b, and distance_km columns."
            )

        return list(reader)

# Author: Kristel Hernandez
def save_routes(routes):
    """Save updated route records to routes.csv.

    Parameters:
        routes: List of route dictionaries to save.

    Returns:
        None. Writes the route records to routes.csv.
    """

    fieldnames = [
        "route_name",
        "stop_a",
        "stop_b",
        "distance_km"
    ]

    with open(ROUTES_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(routes)



# ADD STOP
# Author: Kristel Hernandez
def add_stop():
    """Add a new stop after checking for duplicates.

    Parameters:
        None.

    Returns:
        None. Saves a new stop if it is valid and not a duplicate.
    """

    try:
        stops = load_stops()

        stop_name = input("Enter new stop name: ").strip()

        if not stop_name:
            print("Stop name cannot be empty.")
            return

        for stop in stops:
            if stop.lower() == stop_name.lower():
                print("This stop already exists.")
                return

        stops.append(stop_name)
        save_stops(stops)

        print(f"{stop_name} successfully added!")

    except (OSError, ValueError, csv.Error) as error:
        print(f"Unable to add stop: {error}")



# REMOVE STOP AND CONNECTED ROUTE SEGMENTS
# Author: Kristel Hernandez
def remove_stop():
    """Remove a stop and all route segments connected to it.

    Parameters:
        None.

    Returns:
        None. Removes the selected stop and its connected
        route segments from the CSV files.
    """

    try:
        stops = load_stops()
        routes = load_routes()

        stop_name = input("Enter stop name to remove: ").strip()

        matching_stop = None

        for stop in stops:
            if stop.lower() == stop_name.lower():
                matching_stop = stop
                break

        if matching_stop is None:
            print("Stop not found.")
            return

        # Remove the selected stop.
        updated_stops = [
            stop for stop in stops
            if stop.lower() != matching_stop.lower()
        ]

        # Remove all route segments connected to the stop.
        updated_routes = [
            route for route in routes
            if (
                route["stop_a"].lower() != matching_stop.lower()
                and route["stop_b"].lower() != matching_stop.lower()
            )
        ]

        # Save the updated CSV files.
        save_stops(updated_stops)
        save_routes(updated_routes)

        print(
            f"{matching_stop} and all its connected "
            "route segments successfully removed!"
        )

    except (OSError, ValueError, csv.Error) as error:
        print(f"Unable to remove stop: {error}")



# VALIDATE DISTANCE
# Author: Kristel Hernandez
def get_valid_distance():
    """Accept a positive distance with at most one decimal place.

    Parameters:
        None.

    Returns:
        A string representing a positive finite distance
        formatted to one decimal place.
    """

    while True:
        distance_input = input(
            "Enter distance in km (example: 2.5): "
        ).strip()

        try:
            distance = Decimal(distance_input)

            if not distance.is_finite():
                print("Please enter a valid finite distance.")
                continue

            if distance <= 0:
                print("Distance must be greater than 0 km.")
                continue

            if distance.as_tuple().exponent < -1:
                print("Distance must have only one decimal place.")
                continue

            return f"{distance:.1f}"

        except InvalidOperation:
            print("Invalid input. Please enter a numeric distance.")



# ADD ONE-WAY OR TWO-WAY ROUTE SEGMENT
# Author: Kristel Hernandez
def add_segment():
    """Add a one-way or two-way route connection.

    Parameters:
        None.

    Returns:
        None. Saves the new connection if the inputs are valid
        and the connection does not already exist.
    """

    try:
        stops = load_stops()
        routes = load_routes()

        route_name = input("Enter route name: ").strip()
        start_input = input("Enter starting stop: ").strip()
        end_input = input("Enter destination stop: ").strip()

        if not route_name:
            print("Route name cannot be empty.")
            return

        # Check whether both stops exist.
        start_stop = None
        end_stop = None

        for stop in stops:
            if stop.lower() == start_input.lower():
                start_stop = stop

            if stop.lower() == end_input.lower():
                end_stop = stop

        if start_stop is None or end_stop is None:
            print("One or both stops do not exist.")
            return

        if start_stop.lower() == end_stop.lower():
            print("Starting stop and destination must be different.")
            return

        # Ask for a valid distance.
        distance = get_valid_distance()

        # Ask for the connection type.
        print("\nConnection Type:")
        print("1. One-way")
        print("2. Two-way")

        choice = input("Enter your choice: ").strip()

        if choice not in ["1", "2"]:
            print("Invalid connection type.")
            return

        # Create the forward route segment.
        new_routes = [
            {
                "route_name": route_name,
                "stop_a": start_stop,
                "stop_b": end_stop,
                "distance_km": distance
            }
        ]

        # Create the reverse segment for two-way connections.
        if choice == "2":
            new_routes.append(
                {
                    "route_name": route_name,
                    "stop_a": end_stop,
                    "stop_b": start_stop,
                    "distance_km": distance
                }
            )

        # Check for duplicate connections.
        for new_route in new_routes:
            for route in routes:
                if (
                    route["route_name"].strip().lower()
                    == route_name.lower()
                    and route["stop_a"].strip().lower()
                    == new_route["stop_a"].lower()
                    and route["stop_b"].strip().lower()
                    == new_route["stop_b"].lower()
                ):
                    print("This route segment already exists.")
                    return

        routes.extend(new_routes)
        save_routes(routes)

        if choice == "1":
            print("One-way route segment successfully added!")
        else:
            print("Two-way route segment successfully added!")

    except (OSError, ValueError, csv.Error) as error:
        print(f"Unable to add route segment: {error}")


# REMOVE ROUTE SEGMENT
# Author: Kristel Hernandez
def remove_segment():
    """Remove a selected route segment and its reverse, if present.

    Parameters:
        None.

    Returns:
        None. Removes the selected connection and its reverse
        under the same route name, if present.
    """

    try:
        routes = load_routes()

        route_name = input("Enter route name: ").strip()
        start_stop = input("Enter starting stop: ").strip()
        end_stop = input("Enter destination stop: ").strip()

        # Check whether the selected connection exists.
        found = False

        for route in routes:
            if (
                route["route_name"].strip().lower() == route_name.lower()
                and route["stop_a"].strip().lower() == start_stop.lower()
                and route["stop_b"].strip().lower() == end_stop.lower()
            ):
                found = True
                break

        if not found:
            print("Route segment not found.")
            return

        # Remove the selected connection and its reverse
        # under the same route name, if present.
        updated_routes = []

        for route in routes:
            is_selected_segment = (
                route["route_name"].strip().lower() == route_name.lower()
                and (
                    (
                        route["stop_a"].strip().lower() == start_stop.lower()
                        and route["stop_b"].strip().lower() == end_stop.lower()
                    )
                    or (
                        route["stop_a"].strip().lower() == end_stop.lower()
                        and route["stop_b"].strip().lower() == start_stop.lower()
                    )
                )
            )

            if not is_selected_segment:
                updated_routes.append(route)

        save_routes(updated_routes)

        print("Route segment successfully removed!")

    except (OSError, ValueError, csv.Error) as error:
        print(f"Unable to remove route segment: {error}")


# ADMIN MENU
# Author: Kristel Hernandez
def admin_menu():
    """Display the Admin Mode menu.

    Parameters:
        None.

    Returns:
        None. Repeats the menu until the user chooses to return
        to the main menu.
    """

    while True:
        print("\n========== ADMIN MODE ==========")
        print("1. Add Stop")
        print("2. Remove Stop")
        print("3. Add Route Segment")
        print("4. Remove Route Segment")
        print("5. Return to Main Menu")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_stop()

        elif choice == "2":
            remove_stop()

        elif choice == "3":
            add_segment()

        elif choice == "4":
            remove_segment()

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# RUN ADMIN MODE INDEPENDENTLY FOR TESTING
if __name__ == "__main__":
    admin_menu()
