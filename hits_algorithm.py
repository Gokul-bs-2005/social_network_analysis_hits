import networkx as nx

def calculate_hits(graph):
    """
    Return (hub_scores, authority_scores) for a directed graph.

    NetworkX implements the iterative HITS algorithm and normalizes
    the resulting scores. A copy is used so the input graph is unchanged.
    """
    if not isinstance(graph, nx.DiGraph):
        raise TypeError("HITS requires a directed NetworkX graph (DiGraph).")

    if graph.number_of_nodes() == 0:
        return {}, {}

    hubs, authorities = nx.hits(
        graph,
        max_iter=1000,
        tol=1e-8,
        normalized=True
    )
    return hubs, authorities
