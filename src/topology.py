import networkx as nx


def generate_connected_network(
    num_nodes=60,
    radius=0.25,
    seed=42
):
    """
    Generate a connected random geometric graph.
    """

    while True:
        G = nx.random_geometric_graph(
            num_nodes,
            radius,
            seed=seed
        )

        if nx.is_connected(G):
            return G

        seed += 1


if __name__ == "__main__":

    G = generate_connected_network()

    print(f"Nodes: {G.number_of_nodes()}")
    print(f"Edges: {G.number_of_edges()}")

    avg_degree = (
        sum(dict(G.degree()).values())
        / G.number_of_nodes()
    )

    print(f"Average Degree: {avg_degree:.2f}")
    print(f"Connected: {nx.is_connected(G)}")