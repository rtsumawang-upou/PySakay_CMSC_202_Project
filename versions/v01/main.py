"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12
"""
import csv

def get_group_settings(seed):
    """Calculate and return the fare settings based on the group seed."""

    base_fare = 11 + (seed % 5)
    base_distance = 3 + (seed % 3)
    extra_km_rate = 1.50 + (seed % 4) * 0.25
    discount_rate = (15 + (seed % 3) * 5) / 100

    settings = {
        "base_fare": base_fare,
        "base_distance": base_distance,
        "extra_km_rate": extra_km_rate,
        "discount_rate": discount_rate
    }

    return settings


def display_start_screen(seed, settings):
    """Display the project information and calculated group settings."""

    members = [
        "Jess David Doria",
        "Marizen Simon",
        "Blessed Valencia",
        "Lea Valdez",
        "Kristel Hernandez",
        "Jethneil Joem Calayan",
        "Romilton Sumawang",
        "Jessamaine Tangoan"
    ]

    print("=" * 50)
    print("        PARA PO! JEEPNEY ROUTE FINDER")
    print("                    PySakay")
    print("=" * 50)
    print("Group 12")
    print()
    print("Group Members:")

    for member in members:
        print(f"- {member}")

    print()
    print(f"Group Seed: {seed}")
    print()
    print("Fare Settings:")
    print(f"Base Fare: P{settings['base_fare']:.2f}")
    print(f"Base Distance: {settings['base_distance']} km")
    print(f"Extra Fare: P{settings['extra_km_rate']:.2f}/km")
    print(f"Discount: {settings['discount_rate'] * 100:.0f}%")
    print("=" * 50)


# ============================================================
# LOAD stops.csv
# ============================================================

def load_stops(filename):
    """Load stop names from stops.csv."""

    stops = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Make sure stops.csv has the required column.
            if reader.fieldnames is None or "stop_name" not in reader.fieldnames:
                print(
                    "Error: stops.csv must contain "
                    "a 'stop_name' column."
                )
                return None

            for row in reader:
                stop_name = row["stop_name"].strip()

                if stop_name:
                    stops.append(stop_name)

        return stops

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        return None

    except OSError:
        print(f"Error: {filename} could not be opened.")
        return None


# ============================================================
# LOAD routes.csv AND CREATE NETWORK DICTIONARY
# ============================================================

def load_network(filename, stops):
    """Load routes.csv and create the network dictionary."""

    network = {}

    # Create one dictionary entry for every stop.
    for stop in stops:
        network[stop] = []

    required_columns = {
        "route_name",
        "stop_a",
        "stop_b",
        "distance_km"
    }

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Check the required routes.csv columns.
            if (
                reader.fieldnames is None
                or not required_columns.issubset(reader.fieldnames)
            ):
                print(
                    "Error: routes.csv must contain "
                    "'route_name', 'stop_a', 'stop_b', "
                    "and 'distance_km'."
                )
                return None

            for row in reader:
                route_name = row["route_name"].strip()
                stop_a = row["stop_a"].strip()
                stop_b = row["stop_b"].strip()

                try:
                    distance_km = float(row["distance_km"])

                except ValueError:
                    print(
                        "Error: Invalid distance found "
                        "in routes.csv."
                    )
                    return None

                # Both stops must exist in stops.csv.
                if stop_a not in network or stop_b not in network:
                    print(
                        f"Error: {stop_a} or {stop_b} "
                        "is not listed in stops.csv."
                    )
                    return None

                # Add the route to the network.
                network[stop_a].append(
                    (stop_b, distance_km, route_name)
                )

        return network

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        return None

    except OSError:
        print(f"Error: {filename} could not be opened.")
        return None

def find_paths(current, destination, network, visited, path):
    """Recursively find all paths from current to destination."""

    if current == destination:
        return [path]

    visited.append(current)
    all_paths = []

    for neighbor, distance, route_name in network.get(current, []):
        if neighbor not in visited:
            new_path = path.copy()

            connection = {
                "route_name": route_name,
                "from_stop": current,
                "to_stop": neighbor,
                "distance_km": distance
            }

            new_path.append(connection)

            results = find_paths(
                neighbor,
                destination,
                network,
                visited.copy(),
                new_path
            )

            all_paths.extend(results)

    return all_paths


def display_paths(paths):
    """Display the paths returned by the recursive path finder."""

    if not paths:
        print("No path found.")
        return

    print(f"{len(paths)} path(s) found.")

    for path_number, path in enumerate(paths, start=1):
        print()
        print(f"Path {path_number}:")

        total_distance = 0

        for connection in path:
            print(
                f"{connection['from_stop']} -> "
                f"{connection['to_stop']} "
                f"({connection['route_name']}, "
                f"{connection['distance_km']} km)"
            )
            total_distance += connection["distance_km"]

        print(f"Total distance: {total_distance:.1f} km")


def run_path_finder(network):
    """Ask for an origin and destination and display possible paths."""

    print()
    print("Find a Route")

    origin = input("Enter origin: ").strip()
    destination = input("Enter destination: ").strip()

    if origin not in network:
        print("Origin was not found in the network.")
        return

    if destination not in network:
        print("Destination was not found in the network.")
        return

    if origin == destination:
        print("Origin and destination must be different.")
        return

    paths = find_paths(
        origin,
        destination,
        network,
        [],
        []
    )

    display_paths(paths)

def get_valid_menu_choice():
    """Keep asking until the user enters a whole number from 1 to 5."""

    while True:
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "":
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if not choice.isdigit():
            print("Invalid input. Please enter a whole number from 1 to 5.")
            continue

        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Invalid choice. Please select an option from 1 to 5.")
            continue

        return choice


def main_menu(network):
    """Display the main menu and repeat until the user chooses Exit."""

    running = True

    while running:
        print()
        print("Main Menu")
        print("1. Find a Route")
        print("2. View All Stops")
        print("3. Admin Mode")
        print("4. Most Searched Destinations")
        print("5. Exit")

        menu_choice = get_valid_menu_choice()

        if menu_choice == 1:
            run_path_finder(network)

        elif menu_choice == 2:
            # Replace with the View All Stops function later.
            print("View All Stops selected.")

        elif menu_choice == 3:
            # Replace with the Admin Mode function later.
            print("Admin Mode selected.")

        elif menu_choice == 4:
            # Replace with the Most Searched Destinations function later.
            print("Most Searched Destinations selected.")

        elif menu_choice == 5:
            print("Thank you for using PySakay!")
            running = False


def main():
    """Start the PySakay program."""

    seed = 7614
    settings = get_group_settings(seed)

    display_start_screen(seed, settings)

    # Load stops from stops.csv
    stops = load_stops("Data/stops.csv")

    if stops is None:
        print(
            "PySakay cannot continue because "
            "stops.csv could not be loaded."
        )
        return

    # Load routes and build the network dictionary
    network = load_network(
        "Data/routes.csv",
        stops
    )

    if network is None:
        print(
            "PySakay cannot continue because "
            "routes.csv could not be loaded."
        )
        return

    print()
    print("Stops and routes loaded successfully.")

    main_menu(network)


if __name__ == "__main__":
    main()
