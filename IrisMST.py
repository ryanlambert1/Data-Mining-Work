import pandas as pd
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

def create_graph(data):
    G = nx.Graph()
    num_iris = data.shape[1]

    G.add_nodes_from(range(num_iris))

    for i in range(num_iris):
        for j in range(i + 1, num_iris):
            distance = euclidean_distance(data[:, i], data[:, j])
            G.add_edge(i, j, weight=distance)
    
    return G

def plot_graph(G, mst_edges):
    pos = nx.spring_layout(G)
    plt.figure(figsize=(12, 12))
    
    nx.draw_networkx_nodes(G, pos, node_size=200)
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='lightgray')
    nx.draw_networkx_edges(G, pos, edgelist=mst_edges, edge_color='y', width=3)
    nx.draw_networkx_labels(G, pos, font_size=10, font_family='sans-serif')

    
    plt.title("MST for Iris Features")
    plt.show()

def main():
    file_path = 'Iris.csv'
    df = pd.read_csv(file_path)

    df_numeric = df.drop(columns=['Id', 'Species'])
    if df_numeric.empty:
        raise ValueError("No useable data.")

    scaler = StandardScaler()
    data = scaler.fit_transform(df_numeric.values.T)

    G = create_graph(data)
    mst = nx.minimum_spanning_tree(G)

    mst_edges = list(mst.edges(data=True))
    
    print("MST for Iris Features:")
    for edge in mst_edges:
        print(f"Edge: {edge[0]} - {edge[1]} (Distance: {edge[2]['weight']:.2f})")

    plot_graph(G, mst_edges)

if __name__ == '__main__':
    main()
