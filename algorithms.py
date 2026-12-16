import heapq


def dijkstra(graph, start):
    """
    Dijkstra's shortest path algorithm.

    Works with non-negative edge weights.

    Returns:
        distance
        previous
    """

    if start not in graph:
        raise ValueError(f"Router {start} does not exist.")

    distance = {
        node: float("inf")
        for node in graph
    }

    previous = {
        node: None
        for node in graph
    }

    distance[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        # Ignore outdated queue entries
        if current_distance > distance[current_node]:
            continue

        for neighbor, weight in graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:

                distance[neighbor] = new_distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distance, previous


def bellman_ford(graph, start):
    """
    Bellman-Ford shortest path algorithm.

    Returns:
        distance
        previous

    Returns (None, None) if a negative-weight cycle is detected.
    """

    if start not in graph:
        raise ValueError(f"Router {start} does not exist.")

    nodes = list(graph.keys())

    distance = {
        node: float("inf")
        for node in nodes
    }

    previous = {
        node: None
        for node in nodes
    }

    distance[start] = 0

    edges = []

    for source in graph:

        for destination, weight in graph[source]:

            edges.append(
                (source, destination, weight)
            )

    # Relax edges |V|-1 times
    for _ in range(len(nodes) - 1):

        updated = False

        for source, destination, weight in edges:

            if distance[source] == float("inf"):
                continue

            new_distance = (
                distance[source] + weight
            )

            if new_distance < distance[destination]:

                distance[destination] = new_distance
                previous[destination] = source

                updated = True

        if not updated:
            break

    # Check for negative-weight cycle
    for source, destination, weight in edges:

        if distance[source] == float("inf"):
            continue

        if (
            distance[source] + weight
            < distance[destination]
        ):
            return None, None

    return distance, previous


def floyd_warshall(graph):
    """
    Floyd-Warshall all-pairs shortest path algorithm.

    Returns:
        distance
        next_node
    """

    nodes = list(graph.keys())

    distance = {
        source: {
            destination: float("inf")
            for destination in nodes
        }
        for source in nodes
    }

    next_node = {
        source: {
            destination: None
            for destination in nodes
        }
        for source in nodes
    }

    # Distance from a node to itself
    for node in nodes:

        distance[node][node] = 0
        next_node[node][node] = node

    # Add direct links
    for source in graph:

        for destination, weight in graph[source]:

            if weight < distance[source][destination]:

                distance[source][destination] = weight
                next_node[source][destination] = destination

    # Main Floyd-Warshall computation
    for middle in nodes:

        for source in nodes:

            if distance[source][middle] == float("inf"):
                continue

            for destination in nodes:

                if distance[middle][destination] == float("inf"):
                    continue

                new_distance = (
                    distance[source][middle]
                    + distance[middle][destination]
                )

                if new_distance < distance[source][destination]:

                    distance[source][destination] = new_distance

                    next_node[source][destination] = (
                        next_node[source][middle]
                    )

    return distance, next_node


def get_path(previous, start, destination):
    """
    Reconstruct a path from Dijkstra or Bellman-Ford results.
    """

    if previous is None:
        return []

    if start not in previous:
        return []

    if destination not in previous:
        return []

    path = []

    current = destination

    while current is not None:

        path.append(current)

        if current == start:
            break

        current = previous[current]

    if not path:
        return []

    if path[-1] != start:
        return []

    path.reverse()

    return path


def get_floyd_path(next_node, start, destination):
    """
    Reconstruct a path from Floyd-Warshall results.
    """

    if next_node is None:
        return []

    if start not in next_node:
        return []

    if destination not in next_node[start]:
        return []

    if next_node[start][destination] is None:
        return []

    path = [start]

    current = start

    # Prevent infinite loops in case of unexpected data
    maximum_steps = len(next_node) + 1

    steps = 0

    while current != destination:

        current = next_node[current][destination]

        if current is None:
            return []

        path.append(current)

        steps += 1

        if steps > maximum_steps:
            return []

    return path