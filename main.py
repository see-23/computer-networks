import tkinter as tk
from tkinter import ttk, messagebox
import time

import networkx as nx
import matplotlib.pyplot as plt

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from algorithms import (
    dijkstra,
    bellman_ford,
    floyd_warshall,
    get_path,
    get_floyd_path
)

from network import (
    create_network,
    add_link,
    remove_link,
    calculate_path_cost
)


# ============================================================
# GLOBAL NETWORK
# ============================================================

graph = create_network()

last_results = {}


# ============================================================
# APPLICATION WINDOW
# ============================================================

window = tk.Tk()

window.title("Routing Algorithm Simulator")

window.geometry("1400x850")

window.minsize(1100, 700)


# ============================================================
# COLORS
# ============================================================

BACKGROUND = "#f4f6f8"
PANEL = "#ffffff"
HEADER = "#1f2937"
TEXT = "#1f2937"
ACCENT = "#2563eb"
SUCCESS = "#16a34a"
DANGER = "#dc2626"
BORDER = "#d1d5db"


window.configure(bg=BACKGROUND)


# ============================================================
# TKINTER STYLE
# ============================================================

style = ttk.Style()

try:
    style.theme_use("clam")
except tk.TclError:
    pass


style.configure(
    "TCombobox",
    padding=6,
    font=("Arial", 10)
)

style.configure(
    "Treeview",
    rowheight=30,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    window,
    bg=HEADER,
    height=90
)

header.pack(
    fill="x"
)

header.pack_propagate(False)


title_label = tk.Label(
    header,
    text="ROUTING ALGORITHM SIMULATOR",
    bg=HEADER,
    fg="white",
    font=("Arial", 24, "bold")
)

title_label.pack(
    pady=(15, 2)
)


subtitle_label = tk.Label(
    header,
    text="Dijkstra  •  Bellman-Ford  •  Floyd-Warshall",
    bg=HEADER,
    fg="#d1d5db",
    font=("Arial", 11)
)

subtitle_label.pack()


# ============================================================
# MAIN CONTENT
# ============================================================

main_frame = tk.Frame(
    window,
    bg=BACKGROUND
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=15
)


# ============================================================
# LEFT CONTROL PANEL
# ============================================================

control_panel = tk.Frame(
    main_frame,
    bg=PANEL,
    bd=1,
    relief="solid",
    width=330
)

control_panel.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

control_panel.pack_propagate(False)


# ------------------------------------------------------------
# Network Management
# ------------------------------------------------------------

network_title = tk.Label(
    control_panel,
    text="NETWORK MANAGEMENT",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 13, "bold")
)

network_title.pack(
    anchor="w",
    padx=20,
    pady=(20, 15)
)


# Add Link Section

add_title = tk.Label(
    control_panel,
    text="Add / Update Link",
    bg=PANEL,
    fg=ACCENT,
    font=("Arial", 11, "bold")
)

add_title.pack(
    anchor="w",
    padx=20,
    pady=(0, 8)
)


tk.Label(
    control_panel,
    text="Router 1",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


add_source_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

add_source_box.pack(
    padx=20,
    pady=(3, 8)
)


tk.Label(
    control_panel,
    text="Router 2",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


add_destination_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

add_destination_box.pack(
    padx=20,
    pady=(3, 8)
)


tk.Label(
    control_panel,
    text="Link Cost",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


cost_entry = tk.Entry(
    control_panel,
    width=28,
    font=("Arial", 10),
    bd=1,
    relief="solid"
)

cost_entry.pack(
    padx=20,
    pady=(3, 10)
)


def add_link_to_network():
    """
    Add or update a network link.
    """

    source = add_source_box.get()
    destination = add_destination_box.get()
    cost = cost_entry.get()

    try:

        add_link(
            graph,
            source,
            destination,
            cost
        )

        update_router_boxes()

        cost_entry.delete(
            0,
            tk.END
        )

        status_label.config(
            text=f"Link {source} ↔ {destination} added successfully.",
            fg=SUCCESS
        )

        draw_network()

    except ValueError as error:

        messagebox.showerror(
            "Invalid Link",
            str(error)
        )


add_button = tk.Button(
    control_panel,
    text="ADD / UPDATE LINK",
    command=add_link_to_network,
    bg=ACCENT,
    fg="white",
    activebackground=ACCENT,
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    width=25,
    height=2
)

add_button.pack(
    padx=20,
    pady=(0, 20)
)


# ------------------------------------------------------------
# Remove Link Section
# ------------------------------------------------------------

remove_title = tk.Label(
    control_panel,
    text="Remove Link",
    bg=PANEL,
    fg=DANGER,
    font=("Arial", 11, "bold")
)

remove_title.pack(
    anchor="w",
    padx=20,
    pady=(0, 8)
)


tk.Label(
    control_panel,
    text="Router 1",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


remove_source_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

remove_source_box.pack(
    padx=20,
    pady=(3, 8)
)


tk.Label(
    control_panel,
    text="Router 2",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


remove_destination_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

remove_destination_box.pack(
    padx=20,
    pady=(3, 10)
)


def remove_link_from_network():
    """
    Remove a network link.
    """

    source = remove_source_box.get()
    destination = remove_destination_box.get()

    try:

        remove_link(
            graph,
            source,
            destination
        )

        status_label.config(
            text=f"Link {source} ↔ {destination} removed successfully.",
            fg=SUCCESS
        )

        draw_network()

    except ValueError as error:

        messagebox.showerror(
            "Remove Link",
            str(error)
        )


remove_button = tk.Button(
    control_panel,
    text="REMOVE LINK",
    command=remove_link_from_network,
    bg=DANGER,
    fg="white",
    activebackground=DANGER,
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    width=25,
    height=2
)

remove_button.pack(
    padx=20,
    pady=(0, 20)
)


# ------------------------------------------------------------
# Reset Network
# ------------------------------------------------------------

def reset_network():
    """
    Restore the original network.
    """

    global graph

    graph = create_network()

    update_router_boxes()

    source_box.set("A")
    destination_box.set("D")

    status_label.config(
        text="Network restored to the default configuration.",
        fg=SUCCESS
    )

    clear_results()

    draw_network()


reset_button = tk.Button(
    control_panel,
    text="RESET NETWORK",
    command=reset_network,
    bg="#6b7280",
    fg="white",
    activebackground="#6b7280",
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    width=25
)

reset_button.pack(
    padx=20,
    pady=(0, 20)
)


# ============================================================
# SOURCE / DESTINATION
# ============================================================

routing_title = tk.Label(
    control_panel,
    text="ROUTING ANALYSIS",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 13, "bold")
)

routing_title.pack(
    anchor="w",
    padx=20,
    pady=(10, 15)
)


tk.Label(
    control_panel,
    text="Source Router",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


source_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

source_box.pack(
    padx=20,
    pady=(3, 10)
)


tk.Label(
    control_panel,
    text="Destination Router",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
).pack(
    anchor="w",
    padx=20
)


destination_box = ttk.Combobox(
    control_panel,
    state="readonly",
    width=25
)

destination_box.pack(
    padx=20,
    pady=(3, 15)
)


# ============================================================
# RUN ALGORITHMS
# ============================================================

def run_all_algorithms():
    """
    Run Dijkstra, Bellman-Ford and Floyd-Warshall.
    """

    global last_results

    source = source_box.get()
    destination = destination_box.get()

    if not source or not destination:

        messagebox.showwarning(
            "Router Selection",
            "Please select both source and destination routers."
        )

        return

    if source == destination:

        messagebox.showwarning(
            "Router Selection",
            "Source and destination must be different."
        )

        return

    # --------------------------------------------------------
    # Dijkstra
    # --------------------------------------------------------

    start_time = time.perf_counter()

    d_distance, d_previous = dijkstra(
        graph,
        source
    )

    d_end = time.perf_counter()

    d_time = d_end - start_time

    d_path = get_path(
        d_previous,
        source,
        destination
    )


    # --------------------------------------------------------
    # Bellman-Ford
    # --------------------------------------------------------

    start_time = time.perf_counter()

    b_distance, b_previous = bellman_ford(
        graph,
        source
    )

    b_end = time.perf_counter()

    b_time = b_end - start_time

    if b_distance is not None:

        b_path = get_path(
            b_previous,
            source,
            destination
        )

    else:

        b_path = []


    # --------------------------------------------------------
    # Floyd-Warshall
    # --------------------------------------------------------

    start_time = time.perf_counter()

    f_distance, f_next = floyd_warshall(
        graph
    )

    f_end = time.perf_counter()

    f_time = f_end - start_time

    f_path = get_floyd_path(
        f_next,
        source,
        destination
    )


    # --------------------------------------------------------
    # Store results
    # --------------------------------------------------------

    last_results = {
        "Dijkstra": {
            "path": d_path,
            "cost": (
                d_distance[destination]
                if d_path
                else float("inf")
            ),
            "time": d_time
        },

        "Bellman-Ford": {
            "path": b_path,
            "cost": (
                b_distance[destination]
                if b_distance is not None and b_path
                else float("inf")
            ),
            "time": b_time
        },

        "Floyd-Warshall": {
            "path": f_path,
            "cost": (
                f_distance[source][destination]
                if f_path
                else float("inf")
            ),
            "time": f_time
        }
    }


    # --------------------------------------------------------
    # Update result table
    # --------------------------------------------------------

    for item in results_table.get_children():

        results_table.delete(item)


    for algorithm_name, result in last_results.items():

        path = result["path"]

        if path:

            path_text = " → ".join(path)

            cost = result["cost"]

            if isinstance(cost, float) and cost.is_integer():
                cost = int(cost)

            execution_time = (
                f"{result['time']:.8f}"
            )

        else:

            path_text = "No path available"
            cost = "∞"
            execution_time = (
                f"{result['time']:.8f}"
            )


        results_table.insert(
            "",
            "end",
            values=(
                algorithm_name,
                path_text,
                cost,
                execution_time
            )
        )


    # --------------------------------------------------------
    # Update explanation panel
    # --------------------------------------------------------

    update_path_explanation(
        source,
        destination
    )


    # --------------------------------------------------------
    # Draw network
    # --------------------------------------------------------

    draw_network(
        selected_algorithm="Dijkstra"
    )


    status_label.config(
        text=(
            f"Routing analysis completed: "
            f"{source} → {destination}"
        ),
        fg=SUCCESS
    )


run_button = tk.Button(
    control_panel,
    text="RUN ALL ALGORITHMS",
    command=run_all_algorithms,
    bg=SUCCESS,
    fg="white",
    activebackground=SUCCESS,
    activeforeground="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    cursor="hand2",
    width=25,
    height=2
)

run_button.pack(
    padx=20,
    pady=(0, 10)
)


# ============================================================
# PATH VISUALIZATION
# ============================================================

visualize_title = tk.Label(
    control_panel,
    text="Visualize Algorithm Path",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10, "bold")
)

visualize_title.pack(
    anchor="w",
    padx=20,
    pady=(10, 5)
)


algorithm_box = ttk.Combobox(
    control_panel,
    state="readonly",
    values=[
        "Dijkstra",
        "Bellman-Ford",
        "Floyd-Warshall"
    ],
    width=25
)

algorithm_box.set("Dijkstra")

algorithm_box.pack(
    padx=20,
    pady=(0, 8)
)


def visualize_selected_algorithm():
    """
    Highlight the path calculated by the selected algorithm.
    """

    if not last_results:

        messagebox.showinfo(
            "Run Algorithms First",
            "Run all algorithms before visualizing a path."
        )

        return

    selected = algorithm_box.get()

    draw_network(
        selected_algorithm=selected
    )


visualize_button = tk.Button(
    control_panel,
    text="SHOW SELECTED PATH",
    command=visualize_selected_algorithm,
    bg=ACCENT,
    fg="white",
    activebackground=ACCENT,
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    width=25
)

visualize_button.pack(
    padx=20,
    pady=(0, 10)
)


# ============================================================
# PERFORMANCE BUTTON
# ============================================================

def show_performance():
    """
    Open the performance comparison graph.
    """

    from network import generate_random_network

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

    for size in sizes:

        test_graph = generate_random_network(
            size
        )

        source = list(
            test_graph.keys()
        )[0]


        start = time.perf_counter()

        dijkstra(
            test_graph,
            source
        )

        end = time.perf_counter()

        dijkstra_times.append(
            end - start
        )


        start = time.perf_counter()

        bellman_ford(
            test_graph,
            source
        )

        end = time.perf_counter()

        bellman_times.append(
            end - start
        )


        start = time.perf_counter()

        floyd_warshall(
            test_graph
        )

        end = time.perf_counter()

        floyd_times.append(
            end - start
        )


    performance_window = tk.Toplevel(
        window
    )

    performance_window.title(
        "Algorithm Performance Comparison"
    )

    performance_window.geometry(
        "900x650"
    )


    figure = plt.Figure(
        figsize=(9, 6),
        dpi=100
    )

    axis = figure.add_subplot(111)


    axis.plot(
        sizes,
        dijkstra_times,
        marker="o",
        label="Dijkstra"
    )

    axis.plot(
        sizes,
        bellman_times,
        marker="o",
        label="Bellman-Ford"
    )

    axis.plot(
        sizes,
        floyd_times,
        marker="o",
        label="Floyd-Warshall"
    )


    axis.set_xlabel(
        "Number of Routers"
    )

    axis.set_ylabel(
        "Execution Time (seconds)"
    )

    axis.set_title(
        "Routing Algorithm Performance Comparison"
    )

    axis.legend()

    axis.grid(True)


    canvas = FigureCanvasTkAgg(
        figure,
        master=performance_window
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )


performance_button = tk.Button(
    control_panel,
    text="SHOW PERFORMANCE GRAPH",
    command=show_performance,
    bg="#7c3aed",
    fg="white",
    activebackground="#7c3aed",
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    width=25
)

performance_button.pack(
    padx=20,
    pady=(0, 20)
)


# ============================================================
# RIGHT SIDE
# ============================================================

right_frame = tk.Frame(
    main_frame,
    bg=BACKGROUND
)

right_frame.pack(
    side="left",
    fill="both",
    expand=True
)


# ============================================================
# NETWORK VISUALIZATION PANEL
# ============================================================

network_panel = tk.Frame(
    right_frame,
    bg=PANEL,
    bd=1,
    relief="solid"
)

network_panel.pack(
    fill="both",
    expand=True
)


network_heading = tk.Label(
    network_panel,
    text="NETWORK TOPOLOGY",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 14, "bold")
)

network_heading.pack(
    anchor="w",
    padx=15,
    pady=(12, 5)
)


network_info = tk.Label(
    network_panel,
    text=(
        "Add or remove links and run an algorithm "
        "to visualize the calculated shortest path."
    ),
    bg=PANEL,
    fg="#6b7280",
    font=("Arial", 10)
)

network_info.pack(
    anchor="w",
    padx=15,
    pady=(0, 5)
)


# Matplotlib Figure

figure = plt.Figure(
    figsize=(7, 5),
    dpi=100
)

axis = figure.add_subplot(111)


canvas = FigureCanvasTkAgg(
    figure,
    master=network_panel
)

canvas.get_tk_widget().pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


# ============================================================
# RESULTS PANEL
# ============================================================

results_panel = tk.Frame(
    right_frame,
    bg=PANEL,
    bd=1,
    relief="solid"
)

results_panel.pack(
    fill="x",
    pady=(15, 0)
)


results_heading = tk.Label(
    results_panel,
    text="ALGORITHM RESULTS",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 13, "bold")
)

results_heading.pack(
    anchor="w",
    padx=15,
    pady=(10, 5)
)


columns = (
    "Algorithm",
    "Shortest Path",
    "Total Cost",
    "Execution Time"
)


results_table = ttk.Treeview(
    results_panel,
    columns=columns,
    show="headings",
    height=4
)


for column in columns:

    results_table.heading(
        column,
        text=column
    )


results_table.column(
    "Algorithm",
    width=140,
    anchor="center"
)

results_table.column(
    "Shortest Path",
    width=350,
    anchor="center"
)

results_table.column(
    "Total Cost",
    width=120,
    anchor="center"
)

results_table.column(
    "Execution Time",
    width=170,
    anchor="center"
)


results_table.pack(
    fill="x",
    padx=15,
    pady=(5, 15)
)


# ============================================================
# PATH EXPLANATION
# ============================================================

explanation_frame = tk.Frame(
    right_frame,
    bg=PANEL,
    bd=1,
    relief="solid"
)

explanation_frame.pack(
    fill="x",
    pady=(15, 0)
)


explanation_title = tk.Label(
    explanation_frame,
    text="PATH CALCULATION",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 13, "bold")
)

explanation_title.pack(
    anchor="w",
    padx=15,
    pady=(10, 5)
)


explanation_label = tk.Label(
    explanation_frame,
    text="Run the algorithms to see how the path is calculated.",
    bg=PANEL,
    fg=TEXT,
    justify="left",
    anchor="w",
    font=("Arial", 10)
)

explanation_label.pack(
    fill="x",
    padx=15,
    pady=(0, 12)
)


# ============================================================
# STATUS BAR
# ============================================================

status_label = tk.Label(
    window,
    text="Ready. Configure the network or run the algorithms.",
    bg="#e5e7eb",
    fg=TEXT,
    anchor="w",
    font=("Arial", 9)
)

status_label.pack(
    fill="x",
    side="bottom"
)


# ============================================================
# UPDATE ROUTER COMBOBOXES
# ============================================================

def update_router_boxes():
    """
    Update all router selection boxes.
    """

    nodes = sorted(
        graph.keys()
    )

    add_source_box["values"] = nodes
    add_destination_box["values"] = nodes

    remove_source_box["values"] = nodes
    remove_destination_box["values"] = nodes

    source_box["values"] = nodes
    destination_box["values"] = nodes

    if nodes:

        if source_box.get() not in nodes:
            source_box.set(nodes[0])

        if destination_box.get() not in nodes:

            if len(nodes) > 1:
                destination_box.set(nodes[1])

            else:
                destination_box.set(nodes[0])


        if add_source_box.get() not in nodes:
            add_source_box.set(nodes[0])

        if add_destination_box.get() not in nodes:

            if len(nodes) > 1:
                add_destination_box.set(nodes[1])

            else:
                add_destination_box.set(nodes[0])


        if remove_source_box.get() not in nodes:
            remove_source_box.set(nodes[0])

        if remove_destination_box.get() not in nodes:

            if len(nodes) > 1:
                remove_destination_box.set(nodes[1])

            else:
                remove_destination_box.set(nodes[0])


# ============================================================
# DRAW NETWORK
# ============================================================

def draw_network(selected_algorithm=None):
    """
    Draw the current network.

    If selected_algorithm is provided,
    its shortest path is highlighted.
    """

    axis.clear()

    G = nx.Graph()

    # Add routers
    for node in graph:

        G.add_node(node)

    # Add links
    for source in graph:

        for destination, weight in graph[source]:

            G.add_edge(
                source,
                destination,
                weight=weight
            )


    if len(G.nodes) == 0:

        axis.set_title(
            "Network is empty"
        )

        canvas.draw()

        return


    # Stable layout
    position = nx.spring_layout(
        G,
        seed=10,
        k=1.5
    )


    # Draw normal nodes
    nx.draw_networkx_nodes(
        G,
        position,
        ax=axis,
        node_size=1800
    )


    # Draw normal edges
    nx.draw_networkx_edges(
        G,
        position,
        ax=axis,
        width=2
    )


    # Draw labels
    nx.draw_networkx_labels(
        G,
        position,
        ax=axis,
        font_size=13,
        font_weight="bold"
    )


    # Edge weights
    labels = nx.get_edge_attributes(
        G,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        G,
        position,
        edge_labels=labels,
        ax=axis,
        font_size=10
    )


    # --------------------------------------------------------
    # Highlight selected shortest path
    # --------------------------------------------------------

    if selected_algorithm in last_results:

        path = last_results[
            selected_algorithm
        ]["path"]


        if path and len(path) > 1:

            path_edges = []

            for i in range(
                len(path) - 1
            ):

                path_edges.append(
                    (
                        path[i],
                        path[i + 1]
                    )
                )


            nx.draw_networkx_edges(
                G,
                position,
                edgelist=path_edges,
                ax=axis,
                width=5,
                edge_color="green"
            )


            nx.draw_networkx_nodes(
                G,
                position,
                nodelist=path,
                ax=axis,
                node_size=2000,
                node_color="lightgreen"
            )


            nx.draw_networkx_labels(
                G,
                position,
                labels={
                    node: node
                    for node in path
                },
                ax=axis,
                font_size=13,
                font_weight="bold"
            )


    title = "Computer Network Topology"

    if selected_algorithm:

        title += (
            f" - {selected_algorithm} Path"
        )


    axis.set_title(
        title,
        fontsize=14,
        fontweight="bold"
    )

    axis.axis("off")

    figure.tight_layout()

    canvas.draw()


# ============================================================
# PATH EXPLANATION
# ============================================================

def format_path_calculation(path):
    """
    Convert a path into a cost calculation.

    Example:
        A -> C -> D

    becomes:
        A -> C (2) + C -> D (1) = 3
    """

    if not path:

        return "No path available."

    if len(path) == 1:

        return path[0]


    parts = []

    total = 0

    for i in range(
        len(path) - 1
    ):

        source = path[i]

        destination = path[i + 1]

        cost = None

        for neighbor, weight in graph[source]:

            if neighbor == destination:

                cost = weight

                break


        if cost is None:

            return "Invalid path."


        parts.append(
            f"{source} → {destination} ({cost})"
        )

        total += cost


    return (
        " + ".join(parts)
        + f" = {total}"
    )


def update_path_explanation(
    source,
    destination
):
    """
    Display the path calculation of all algorithms.
    """

    if not last_results:

        explanation_label.config(
            text="No algorithm results available."
        )

        return


    lines = []

    lines.append(
        f"Route Analysis: {source} → {destination}"
    )

    lines.append("")


    for algorithm_name in [
        "Dijkstra",
        "Bellman-Ford",
        "Floyd-Warshall"
    ]:

        result = last_results[
            algorithm_name
        ]

        path = result["path"]


        if path:

            calculation = format_path_calculation(
                path
            )

            lines.append(
                f"{algorithm_name}: "
                f"{' → '.join(path)}"
            )

            lines.append(
                f"  Cost calculation: {calculation}"
            )

        else:

            lines.append(
                f"{algorithm_name}: No path available."
            )


        lines.append("")


    explanation_label.config(
        text="\n".join(lines)
    )


# ============================================================
# CLEAR RESULTS
# ============================================================

def clear_results():
    """
    Clear previous algorithm results.
    """

    global last_results

    last_results = {}


    for item in results_table.get_children():

        results_table.delete(item)


    explanation_label.config(
        text=(
            "Run the algorithms to see "
            "how the path is calculated."
        )
    )


# ============================================================
# INITIALIZE APPLICATION
# ============================================================

update_router_boxes()

draw_network()


# ============================================================
# START APPLICATION
# ============================================================

window.mainloop()