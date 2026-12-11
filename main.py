"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12
"""

from settings import (
    GROUP_SEED,
    get_group_settings,
    display_start_screen,
    get_valid_menu_choice
)

from network import load_stops, load_network
from path_finder import find_paths
from trip_history import show_top_destinations
from admin import admin_menu
from route_finder import run_route_finder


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

def main_menu(network, stops):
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
            run_route_finder(network)

        elif menu_choice == 2:
            print("\n===== AVAILABLE JEEPNEY STOPS =====")

            for number, stop in enumerate(stops, start=1):
                print(f"{number}. {stop}")

            print(f"\nTotal Stops: {len(stops)}")

        elif menu_choice == 3:
            admin_menu()

        elif menu_choice == 4:
            show_top_destinations()

        elif menu_choice == 5:
            print("Thank you for using PySakay!")
            running = False


def main():
    """Start the PySakay program."""

    settings = get_group_settings(GROUP_SEED)
    display_start_screen(GROUP_SEED, settings)

    # Load stops from stops.csv
    stops = load_stops("data/stops.csv")

    if stops is None:
        print(
            "PySakay cannot continue because "
            "stops.csv could not be loaded."
        )
        return

    # Load routes and build the network dictionary
    network = load_network(
        "data/routes.csv",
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

    main_menu(network, stops)


if __name__ == "__main__":
    main()
