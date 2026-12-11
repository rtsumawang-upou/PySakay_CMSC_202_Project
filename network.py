"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

Network and CSV data-loading functions.
"""

import csv
import os


# ============================================================
# DEFAULT DATA
# Used only if stops.csv or routes.csv is missing.
# ============================================================

DEFAULT_STOPS = [
    "Rizal Public Market",
    "FPIP Gate Entrance",
    "S&M Mall",
    "Bagumbayan Central Terminal",
    "Tandang Sora / Demetria Reynado Intersection",
    "Philand Drive",
    "St. James College",
    "Bonifacio East Central School",
    "Waltermore Mart",
    "Bonifacio Bay Mall",
    "Olivarez Plaza",
    "UPLB Main Gate",
    "Raymundo Gate",
    "Monterey Hills",
    "MSH Academy",
    "Ayala Malls Feliz",
    "University of San Carlos - Aguinaldo Campus",
    "Gaisano Country Mall",
    "Aguinaldo Business Park"
]


DEFAULT_ROUTES = [
    # --------------------------------------------------------
    # Rizal Route - bidirectional
    # --------------------------------------------------------
    [
        "Rizal Route",
        "Rizal Public Market",
        "FPIP Gate Entrance",
        2.8
    ],
    [
        "Rizal Route",
        "FPIP Gate Entrance",
        "S&M Mall",
        8.0
    ],
    [
        "Rizal Route",
        "S&M Mall",
        "Bagumbayan Central Terminal",
        1.5
    ],
    [
        "Rizal Route",
        "Bagumbayan Central Terminal",
        "S&M Mall",
        1.5
    ],
    [
        "Rizal Route",
        "S&M Mall",
        "FPIP Gate Entrance",
        8.0
    ],
    [
        "Rizal Route",
        "FPIP Gate Entrance",
        "Rizal Public Market",
        2.8
    ],

    # --------------------------------------------------------
    # Mabini Route - bidirectional
    # --------------------------------------------------------
    [
        "Mabini Route",
        "Tandang Sora / Demetria Reynado Intersection",
        "Philand Drive",
        3.4
    ],
    [
        "Mabini Route",
        "Philand Drive",
        "St. James College",
        2.5
    ],
    [
        "Mabini Route",
        "St. James College",
        "Bagumbayan Central Terminal",
        2.0
    ],
    [
        "Mabini Route",
        "Bagumbayan Central Terminal",
        "St. James College",
        2.0
    ],
    [
        "Mabini Route",
        "St. James College",
        "Philand Drive",
        2.5
    ],
    [
        "Mabini Route",
        "Philand Drive",
        "Tandang Sora / Demetria Reynado Intersection",
        3.4
    ],

    # --------------------------------------------------------
    # Bonifacio Route - bidirectional
    # --------------------------------------------------------
    [
        "Bonifacio Route",
        "Bonifacio East Central School",
        "Waltermore Mart",
        5.0
    ],
    [
        "Bonifacio Route",
        "Waltermore Mart",
        "Bonifacio Bay Mall",
        7.0
    ],
    [
        "Bonifacio Route",
        "Bonifacio Bay Mall",
        "Rizal Public Market",
        3.0
    ],
    [
        "Bonifacio Route",
        "Rizal Public Market",
        "Bonifacio Bay Mall",
        3.0
    ],
    [
        "Bonifacio Route",
        "Bonifacio Bay Mall",
        "Waltermore Mart",
        7.0
    ],
    [
        "Bonifacio Route",
        "Waltermore Mart",
        "Bonifacio East Central School",
        5.0
    ],

    # --------------------------------------------------------
    # Jacinto Route - mixed one-way and bidirectional
    # --------------------------------------------------------
    [
        "Jacinto Route",
        "Olivarez Plaza",
        "UPLB Main Gate",
        1.5
    ],
    [
        "Jacinto Route",
        "UPLB Main Gate",
        "Raymundo Gate",
        1.0
    ],
    [
        "Jacinto Route",
        "Raymundo Gate",
        "Bagumbayan Central Terminal",
        1.8
    ],
    [
        "Jacinto Route",
        "Olivarez Plaza",
        "Ayala Malls Feliz",
        3.0
    ],
    [
        "Jacinto Route",
        "Bagumbayan Central Terminal",
        "Raymundo Gate",
        1.8
    ],
    [
        "Jacinto Route",
        "Raymundo Gate",
        "UPLB Main Gate",
        1.0
    ],
    [
        "Jacinto Route",
        "UPLB Main Gate",
        "Olivarez Plaza",
        1.5
    ],

    # --------------------------------------------------------
    # Silang Route - bidirectional
    # --------------------------------------------------------
    [
        "Silang Route",
        "Ayala Malls Feliz",
        "Olivarez Plaza",
        3.0
    ],
    [
        "Silang Route",
        "Monterey Hills",
        "MSH Academy",
        1.3
    ],
    [
        "Silang Route",
        "MSH Academy",
        "Ayala Malls Feliz",
        2.5
    ],
    [
        "Silang Route",
        "Olivarez Plaza",
        "Ayala Malls Feliz",
        3.0
    ],
    [
        "Silang Route",
        "Ayala Malls Feliz",
        "MSH Academy",
        2.5
    ],
    [
        "Silang Route",
        "MSH Academy",
        "Monterey Hills",
        1.3
    ],

    # --------------------------------------------------------
    # Aguinaldo Route - one-way and separate network
    # --------------------------------------------------------
    [
        "Aguinaldo Route",
        "University of San Carlos - Aguinaldo Campus",
        "Gaisano Country Mall",
        1.6
    ],
    [
        "Aguinaldo Route",
        "Gaisano Country Mall",
        "Aguinaldo Business Park",
        4.0
    ],

    # --------------------------------------------------------
    # Del Pilar Route - bidirectional
    # --------------------------------------------------------
    [
        "Del Pilar Route",
        "Rizal Public Market",
        "Bonifacio Bay Mall",
        3.0
    ],
    [
        "Del Pilar Route",
        "Bonifacio Bay Mall",
        "S&M Mall",
        6.0
    ],
    [
        "Del Pilar Route",
        "S&M Mall",
        "Bagumbayan Central Terminal",
        1.5
    ],
    [
        "Del Pilar Route",
        "Bagumbayan Central Terminal",
        "S&M Mall",
        1.5
    ],
    [
        "Del Pilar Route",
        "S&M Mall",
        "Bonifacio Bay Mall",
        6.0
    ],
    [
        "Del Pilar Route",
        "Bonifacio Bay Mall",
        "Rizal Public Market",
        3.0
    ],

    # --------------------------------------------------------
    # Luna Route - bidirectional
    # --------------------------------------------------------
    [
        "Luna Route",
        "S&M Mall",
        "St. James College",
        3.0
    ],
    [
        "Luna Route",
        "St. James College",
        "S&M Mall",
        3.0
    ]
]


# ============================================================
# CREATE DEFAULT DATA FILES
# ============================================================

def create_default_stops(filename):
    """
    Create stops.csv using the project's default stop records.

    Parameters:
        filename (str): Path where stops.csv will be created.

    Returns:
        bool: True when creation succeeds, otherwise False.
    """
    # Author: Blessed Valencia

    try:
        folder = os.path.dirname(filename)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)

            writer.writerow(["stop_name"])

            for stop in DEFAULT_STOPS:
                writer.writerow([stop])

        print(
            "stops.csv was missing and has been "
            "recreated using the default data."
        )

        return True

    except OSError:
        print(
            f"Error: {filename} could not be created."
        )

        return False


def create_default_routes(filename):
    """
    Create routes.csv using the project's default route records.

    Parameters:
        filename (str): Path where routes.csv will be created.

    Returns:
        bool: True when creation succeeds, otherwise False.
    """
    # Author: Blessed Valencia

    try:
        folder = os.path.dirname(filename)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)

            writer.writerow([
                "route_name",
                "stop_a",
                "stop_b",
                "distance_km"
            ])

            writer.writerows(DEFAULT_ROUTES)

        print(
            "routes.csv was missing and has been "
            "recreated using the default data."
        )

        return True

    except OSError:
        print(
            f"Error: {filename} could not be created."
        )

        return False


# ============================================================
# LOAD STOPS
# ============================================================

def load_stops(filename):
    """
    Load and validate stop names from stops.csv.

    If stops.csv is missing, recreate it using the
    project's default stop data.

    Parameters:
        filename (str): Path to stops.csv.

    Returns:
        list: Valid stop names.
        None: If the file cannot be created, loaded,
              or validated.
    """
    # Author: Blessed Valencia

    if not os.path.exists(filename):
        created = create_default_stops(filename)

        if not created:
            return None

    stops = []

    try:
        with open(
            filename,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)

            if (
                reader.fieldnames is None
                or "stop_name" not in reader.fieldnames
            ):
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

    except OSError:
        print(
            f"Error: {filename} could not be opened."
        )

        return None


# ============================================================
# LOAD ROUTES AND BUILD NETWORK DICTIONARY
# ============================================================

def load_network(filename, stops):
    """
    Load and validate routes.csv and build the network dictionary.

    If routes.csv is missing, recreate it using the
    project's default route records.

    Parameters:
        filename (str): Path to routes.csv.
        stops (list): Valid stop names loaded from stops.csv.

    Returns:
        dict: Network dictionary in the form:
              {
                  stop: [
                      (neighbor, distance_km, route_name),
                      ...
                  ]
              }

        None: If the file cannot be created, loaded,
              or validated.
    """
    # Author: Blessed Valencia

    if not os.path.exists(filename):
        created = create_default_routes(filename)

        if not created:
            return None

    network = {}

    # Create a network entry for every stop.
    for stop in stops:
        network[stop] = []

    required_columns = {
        "route_name",
        "stop_a",
        "stop_b",
        "distance_km"
    }

    try:
        with open(
            filename,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)

            if (
                reader.fieldnames is None
                or not required_columns.issubset(
                    reader.fieldnames
                )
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

                # Required fields cannot be empty.
                if (
                    not route_name
                    or not stop_a
                    or not stop_b
                ):
                    print(
                        "Error: routes.csv contains "
                        "an incomplete route record."
                    )

                    return None

                try:
                    distance_km = float(
                        row["distance_km"]
                    )

                except (ValueError, TypeError):
                    print(
                        "Error: Invalid distance found "
                        "in routes.csv."
                    )

                    return None

                # Route distances must be positive.
                if distance_km <= 0:
                    print(
                        "Error: Route distance must "
                        "be greater than 0."
                    )

                    return None

                # Every route stop must exist in stops.csv.
                if (
                    stop_a not in network
                    or stop_b not in network
                ):
                    print(
                        f"Error: {stop_a} or {stop_b} "
                        "is not listed in stops.csv."
                    )

                    return None

                # IMPORTANT:
                # Add only the direction stored in routes.csv.
                #
                # Bidirectional connections already have
                # separate reverse records in routes.csv.
                # One-way routes must remain one-way.
                network[stop_a].append(
                    (
                        stop_b,
                        distance_km,
                        route_name
                    )
                )

        return network

    except OSError:
        print(
            f"Error: {filename} could not be opened."
        )

        return None
