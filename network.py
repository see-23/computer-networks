import random


def create_network():
    """
    Create the default computer network.

    Each router is represented as a node.
    Each connection is represented as:
        (neighbor, link_cost)

    The network is undirected, so every link is stored
    in both directions.
    """

    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("A", 4), ("C", 5), ("D", 3)],
        "C": [("A", 2), ("B", 5), ("D", 1)],
        "D": [("B", 3), ("C", 1)]
    }

    return graph


def add_link(graph, source, destination, weight):
    """
    Add a new bidirectional link between two routers.

    If the link already exists, its cost is updated.
    """

    source = source.strip().upper()
    destination = destination.strip().upper()

    if source == destination:
        raise ValueError("Source and destination routers must be different.")

    if source not in graph:
        raise ValueError(f"Router {source} does not exist.")

    if destination not in graph:
        raise ValueError(f"Router {destination} does not exist.")

    try:
        weight = float(weight)
    except ValueError:
        raise ValueError("Link cost must be a valid number.")

    if weight <= 0:
        raise ValueError("Link cost must be greater than zero.")

    # Convert integer-looking values back to integers
    if weight.is_integer():
        weight = int(weight)

    # Remove existing connection if present
    remove_link(graph, source, destination, silent=True)

    # Add connection in both directions
    graph[source].append((destination, weight))
    graph[destination].append((source, weight))


def remove_link(graph, source, destination, silent=False):
    """
    Remove a bidirectional link between two routers.
    """

    source = source.strip().upper()
    destination = destination.strip().upper()

    if source not in graph:
        if silent:
            return
        raise ValueError(f"Router {source} does not exist.")

    if destination not in graph:
        if silent:
            return
        raise ValueError(f"Router {destination} does not exist.")

    original_source_length = len(graph[source])
    original_destination_length = len(graph[destination])

    graph[source] = [
        (neighbor, weight)
        for neighbor, weight in graph[source]
        if neighbor != destination
    ]

    graph[destination] = [
        (neighbor, weight)
        for neighbor, weight in graph[destination]
        if neighbor != source
    ]

    if not silent:
        if (
            len(graph[source]) == original_source_length
            and len(graph[destination]) == original_destination_length
        ):
            raise ValueError(
                f"No link exists between {source} and {destination}."
            )


def get_link_cost(graph, source, destination):
    """
    Return the cost of a link between two routers.
    """

    for neighbor, weight in graph[source]:
        if neighbor == destination:
            return weight

    return None


def calculate_path_cost(graph, path):
    """
    Calculate the total cost of a path.

    Example:
        A -> C -> D

    Cost:
        A-C + C-D
    """

    if not path or len(path) == 1:
        return 0

    total = 0

    for i in range(len(path) - 1):
        source = path[i]
        destination = path[i + 1]

        cost = get_link_cost(graph, source, destination)

        if cost is None:
            return float("inf")

        total += cost

    return total


def generate_random_network(number_of_nodes):
    """
    Generate a connected random network.

    The function first creates a chain so that every router
    is reachable, then adds additional random links.
    """

    if number_of_nodes < 2:
        raise ValueError("The network must contain at least 2 routers.")

    nodes = []

    for i in range(number_of_nodes):
        nodes.append(chr(65 + i))

    graph = {node: [] for node in nodes}

    # Create a connected backbone
    for i in range(number_of_nodes - 1):

        weight = random.randint(1, 10)

        source = nodes[i]
        destination = nodes[i + 1]

        graph[source].append((destination, weight))
        graph[destination].append((source, weight))

    # Add additional random links
    number_of_extra_links = number_of_nodes

    for _ in range(number_of_extra_links):

        source = random.choice(nodes)
        destination = random.choice(nodes)

        if source == destination:
            continue

        # Avoid duplicate links
        if any(
            neighbor == destination
            for neighbor, weight in graph[source]
        ):
            continue

        weight = random.randint(1, 10)

        graph[source].append((destination, weight))
        graph[destination].append((source, weight))

    return graph