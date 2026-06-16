import networkx as nx


def generate_r_robust_network(
    num_nodes=60,
    radius=0.25,
    r=2,
    seed=42,
    max_attempts=500,
):
    """
    Generate a random geometric graph that is connected and satisfies
    an r-robust proxy using node connectivity.

    In this simulator:
    - Connected means every node can reach every other node.
    - r-robust proxy means node_connectivity(G) >= r.
    - For r=2, the graph has redundancy if one node fails.
    """

    current_seed = seed

    for _ in range(max_attempts):
        G = nx.random_geometric_graph(
            num_nodes,
            radius,
            seed=current_seed,
        )

        if nx.is_connected(G):
            connectivity = nx.node_connectivity(G)

            if connectivity >= r:
                G.graph["seed"] = current_seed
                G.graph["r_robust_proxy"] = connectivity
                G.graph["radius"] = radius
                return G

        current_seed += 1

    raise RuntimeError(
        "Could not generate an r-robust proxy network. "
        "Try increasing radius or max_attempts."
    )


def generate_connected_network(
    num_nodes=60,
    radius=0.25,
    seed=42,
):
    """
    Backward-compatible wrapper.

    Older code can still call generate_connected_network(),
    but now it returns a network that is also r=2 robust by proxy.
    """
    return generate_r_robust_network(
        num_nodes=num_nodes,
        radius=radius,
        r=2,
        seed=seed,
    )


def get_r_robust_proxy_value(G):
    """
    Return the node connectivity of the graph.

    This is our practical proxy for r-robust topology.
    """
    if not nx.is_connected(G):
        return 0

    return nx.node_connectivity(G)


def satisfies_r_robust_proxy(G, r=2):
    """
    Check whether the graph satisfies the r-robust proxy.
    """
    return get_r_robust_proxy_value(G) >= r


def get_disjoint_paths(G, source, target, max_paths=2):
    """
    Return up to max_paths node-disjoint paths between source and target.

    QAMR needs multiple feasible paths between a source and destination.
    """
    try:
        paths = list(nx.node_disjoint_paths(G, source, target))
        return paths[:max_paths]
    except nx.NetworkXException:
        return []


if __name__ == "__main__":
    G = generate_r_robust_network(
        num_nodes=60,
        radius=0.25,
        r=2,
        seed=42,
    )

    avg_degree = sum(dict(G.degree()).values()) / G.number_of_nodes()

    print(f"Nodes: {G.number_of_nodes()}")
    print(f"Edges: {G.number_of_edges()}")
    print(f"Average Degree: {avg_degree:.2f}")
    print(f"Connected: {nx.is_connected(G)}")
    print(f"R-Robust Proxy Value: {get_r_robust_proxy_value(G)}")
    print(f"Satisfies r=2 proxy: {satisfies_r_robust_proxy(G, r=2)}")
    print(f"Seed Used: {G.graph.get('seed')}")

    sample_paths = get_disjoint_paths(G, 0, 10, max_paths=2)
    print(f"Sample disjoint paths from 0 to 10: {len(sample_paths)}")

    for index, path in enumerate(sample_paths, start=1):
        print(f"Path {index}: {path}")