import networkx as nx

def create_network():
    """Create a small directed webpage network for the project demo."""
    graph = nx.DiGraph()

    pages = [
        "Home",
        "Python Tutorial",
        "AI Research",
        "Machine Learning",
        "Data Science",
        "Official Documentation",
        "Research Papers",
        "Programming Guide",
    ]
    graph.add_nodes_from(pages)

    # Each tuple represents a directed hyperlink: source -> destination.
    links = [
        ("Home", "Python Tutorial"),
        ("Home", "AI Research"),
        ("Home", "Data Science"),
        ("Python Tutorial", "Official Documentation"),
        ("Python Tutorial", "Programming Guide"),
        ("AI Research", "Research Papers"),
        ("AI Research", "Machine Learning"),
        ("Data Science", "Machine Learning"),
        ("Data Science", "Research Papers"),
        ("Machine Learning", "Research Papers"),
        ("Machine Learning", "Official Documentation"),
        ("Programming Guide", "Official Documentation"),
        ("Research Papers", "AI Research"),
        ("Official Documentation", "Programming Guide"),
    ]
    graph.add_edges_from(links)
    return graph
