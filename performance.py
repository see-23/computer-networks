import time
import matplotlib.pyplot as plt

from algorithms import (
    dijkstra,
    bellman_ford,
    floyd_warshall
)

from network import generate_random_network


def run_performance_test():
    """
    Compare the execution time of:
        Dijkstra
        Bellman-Ford
        Floyd-Warshall

    using different network sizes.
    """

    sizes = [
        10,
        20,
        30,
        40,
        50
    ]

    dijkstra_times = []
    bellman_times = []
    floyd_times = []


    print("=" * 70)
    print("ROUTING ALGORITHM PERFORMANCE COMPARISON")
    print("=" * 70)


    print(
        "\nRouters\tDijkstra\tBellman-Ford\tFloyd-Warshall"
    )

    print("-" * 70)


    for size in sizes:

        graph = generate_random_network(
            size
        )

        source = list(
            graph.keys()
        )[0]


        # ----------------------------------------------------
        # Dijkstra
        # ----------------------------------------------------

        start = time.perf_counter()

        dijkstra(
            graph,
            source
        )

        end = time.perf_counter()

        dijkstra_time = (
            end - start
        )

        dijkstra_times.append(
            dijkstra_time
        )


        # ----------------------------------------------------
        # Bellman-Ford
        # ----------------------------------------------------

        start = time.perf_counter()

        bellman_ford(
            graph,
            source
        )

        end = time.perf_counter()

        bellman_time = (
            end - start
        )

        bellman_times.append(
            bellman_time
        )


        # ----------------------------------------------------
        # Floyd-Warshall
        # ----------------------------------------------------

        start = time.perf_counter()

        floyd_warshall(
            graph
        )

        end = time.perf_counter()

        floyd_time = (
            end - start
        )

        floyd_times.append(
            floyd_time
        )


        print(
            f"{size}\t"
            f"{dijkstra_time:.8f}\t"
            f"{bellman_time:.8f}\t"
            f"{floyd_time:.8f}"
        )


    print("=" * 70)


    # --------------------------------------------------------
    # Performance graph
    # --------------------------------------------------------

    plt.figure(
        figsize=(10, 6)
    )


    plt.plot(
        sizes,
        dijkstra_times,
        marker="o",
        label="Dijkstra"
    )


    plt.plot(
        sizes,
        bellman_times,
        marker="o",
        label="Bellman-Ford"
    )


    plt.plot(
        sizes,
        floyd_times,
        marker="o",
        label="Floyd-Warshall"
    )


    plt.xlabel(
        "Number of Routers"
    )

    plt.ylabel(
        "Execution Time (seconds)"
    )

    plt.title(
        "Performance Comparison of Routing Algorithms"
    )


    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.show()


    return (
        sizes,
        dijkstra_times,
        bellman_times,
        floyd_times
    )


if __name__ == "__main__":

    run_performance_test()