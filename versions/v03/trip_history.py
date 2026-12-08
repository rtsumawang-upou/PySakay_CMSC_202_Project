"""
Save PySakay trip searches and display popular destinations.
Prepared by: Jess David A. Doria (Project Lead, 2026-31088)
"""

import csv
import os
from datetime import date

HISTORY_FILE = "Data/trip_history.csv"

#Author: Jess David A. Doria
def save_trip_search(origin, destination, selected_path, total_fare):
    """Save a selected route and its calculated fare.

    Parameters:
        origin: Starting stop of the trip.
        destination: Destination stop of the trip.
        selected_path: List of route segment dictionaries.
        total_fare: Calculated fare for the selected trip.

    Returns:
        True after the trip is saved.
    """
    stop_names = [origin]
    for segment in selected_path:
        stop_names.append(segment["to_stop"])

    route_description = " -> ".join(stop_names)
    file_exists = os.path.exists(HISTORY_FILE)

    if not file_exists or os.path.getsize(HISTORY_FILE) == 0:
        write_header = True
    else:
        write_header = False

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if write_header:
            writer.writerow(["date", "origin", "destination", "chosen_path", "fare"])
        writer.writerow([
            date.today().isoformat(), origin, destination,
            route_description, f"{total_fare:.2f}"
        ])

    print("Trip saved.")
    return True

#Author: Jess David A. Doria
def show_top_destinations():
    """Display up to five destinations with the most saved trips.

    Parameters:
        None.

    Returns:
        None. Prints the destinations and their search counts.
    """
    destination_counts = {}

    try:
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                destination = row["destination"]
                if destination in destination_counts:
                    destination_counts[destination] += 1
                else:
                    destination_counts[destination] = 1
    except FileNotFoundError:
        print("No trips yet.")
        return

    if not destination_counts:
        print("No trips yet.")
        return

    sorted_destinations = sorted(
        destination_counts.items(), key=lambda item: item[1], reverse=True
    )

    print("\nTop 5 Most Searched Destinations")
    for rank, (destination, count) in enumerate(sorted_destinations[:5], start=1):
        print(f"{rank}. {destination} - {count} search(es)")
