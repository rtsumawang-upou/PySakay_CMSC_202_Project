def find_paths(current, destination, network, visited, path):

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
