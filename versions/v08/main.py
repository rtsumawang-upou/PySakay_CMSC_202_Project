"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

This module serves as the main entry point of PySakay.
It loads the required data, displays the main menu,
and calls the different features of the program.
"""

from settings import (
    GROUP_SEED,
    get_group_settings,
    display_start_screen,
    get_valid_menu_choice
)

from network import load_stops, load_network
from trip_history import show_top_destinations
from admin import admin_menu
from route_finder import run_route_finder

# Author: Marizen Simon
def main_menu(network, stops):
    """Display the main menu and process the user's choice.

    Parameters:
        network: Dictionary containing jeepney stops
            and their route connections.
        stops: Collection of available jeepney stops.

    Returns:
        None. Repeats the main menu until the user
        chooses to exit the program.
    """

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

# Author: Marizen Simon
def main():
    """Initialize and start the PySakay program.

    Parameters:
        None.

    Returns:
        None. Loads the group settings, stops, and routes
        before opening the main menu. Stops the program
        if the required data cannot be loaded.
    """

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
