### AGENT BASED MODEL DEMO

# imports

import matplotlib.pyplot as plt
import networkx as nx

# underlying graph structure 
 
class Node:
    def __init__(self, id, infected = False):
        self.id = id
        self.infected = infected
        self.edges = {}

class Edge:
    def __init__(self, node_id_1, node_id_2, weight = 1.0):
        self.node_id_1 = node_id_1
        self.node_id_2 = node_id_2
        self.weight = weight

class Graph:
    def __init__(self, nodes = [], edges = []):
        self.nodes = nodes
        self.edges = edges 

# helper function for visualizing the graph

def make_graph(graph, seed=0, infected_color="pink", healthy_color="lightgrey", figsize=(8, 8), save_path=None, show=True):
    nodes_by_id = {node.id: node for node in graph.nodes}
    G = nx.Graph()
  
    for node in graph.nodes:
        G.add_node(node.id)
    for edge in graph.edges:
        G.add_edge(edge.node_id_1, edge.node_id_2, weight=edge.weight)

    if len(G) > 1:
        pos = nx.spring_layout(G, seed=seed, k=2 / len(G) ** 0.5)
    else:
        pos = {n: (0.0, 0.0) for n in G}

    fig, ax = plt.subplots(figsize=figsize)

    max_weight = max((e.weight for e in graph.edges), default=1.0) or 1.0
    widths = [0.5 + 2.0 * (G[u][v]["weight"] / max_weight)
              for u, v in G.edges]

    nx.draw_networkx_edges(G, pos, ax=ax, width=widths, edge_color="#888888")
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=700,
        node_color=[infected_color if nodes_by_id[n].infected else healthy_color
                    for n in G.nodes],
        edgecolors="black", linewidths=1.0)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=11, font_weight="bold", font_color="black")
    nx.draw_networkx_edge_labels(G, pos, ax=ax, font_size=8, label_pos=0.5, edge_labels={(u, v): f"{G[u][v]['weight']:g}" for u, v in G.edges})
  
    ax.set_title(f"{len(G)} nodes, {G.number_of_edges()} edges")
    ax.axis("off")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    if show:
        plt.show()

    return fig

# update function that shows change to graph over time

def update_model(graph, step=1):
    # finish writing the function!
    # graph is the graph, step is the number of time periods that have elapsed
    return

# testing it out with an example graph

ABM = Graph()
ABM.nodes = [Node('A', True), Node('B'), Node('C'), Node('D'), Node('E')]
ABM.edges = [Edge('A', 'B', 5), Edge('A', 'C', 2), Edge('B', 'C', 1), Edge('B', 'D', 3), Edge('C', 'D', 1), Edge('B', 'E', 4), Edge('C', 'E', 3), Edge('D', 'E', 2)]

plt.close("all")  
make_graph(ABM, seed=7, save_path="abm-demo-graph.png")