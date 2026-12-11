"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

This module uses recursion to find all possible paths
between an origin and a destination in the jeepney network.
"""

# Author: Jethneil Joem Calayan
def find_paths(current, destination, network, visited, path):
    """Find all possible paths to the destination using recursion
    without revisiting stops within the same path.

    Parameters:
        current: Current jeepney stop being explored.
        destination: Target jeepney stop.
        network: Dictionary containing jeepney stops and
            their route connections.
        visited: List of stops that have already been visited.
        path: List of route segment dictionaries representing
            the current path.

    Returns:
        A list of all possible paths from the current stop
        to the destination. Returns an empty list if no
        path is found.
    """
    
    # BASE CASE: Destination reached
    if current == destination:
        return [path]

    # Mark current stop as visited
    visited.append(current)

    # Store all possible paths
    all_paths = []

    # RECURSIVE CASE: Explore neighboring stops
    for neighbor, distance, route_name in network[current]:

        if neighbor not in visited:

            # Create a copy of the current path
            new_path = path.copy()

            # Store connection details as a dictionary
            connection = {
                "route_name": route_name,
                "from_stop": current,
                "to_stop": neighbor,
                "distance_km": distance
            }

            new_path.append(connection)

            # Recursive call
            results = find_paths(neighbor,destination, network, visited.copy(), new_path)

            # Collect discovered paths
            all_paths.extend(results)

    return all_paths
