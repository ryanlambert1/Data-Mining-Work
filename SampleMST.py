import pandas as pd
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

def create_graph(data):
    G = nx.Graph()
    num_samples = data.shape[0] #Columns/Samples

    G.add_nodes_from(range(num_samples))

    #Adds weighted edges
    for i in range(num_samples):
        for j in range(i + 1, num_samples):
            distance = euclidean_distance(data[:, i], data[:, j])
            G.add_edge(i, j, weight=distance)
    
    return G

def plot_graph(G, mst_edges):
    pos = nx.spring_layout(G)  #Positions nodes using spring
    plt.figure(figsize=(12, 12))
    
    #Draws all nodes and edges for reference
    nx.draw_networkx_nodes(G, pos, node_size=200)
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='lightgray')

    nx.draw_networkx_edges(G, pos, edgelist=mst_edges, edge_color='y', width=3)
    nx.draw_networkx_labels(G, pos, font_size=10, font_color='black', font_family='sans-serif')
    
    plt.title("MST for Samples")
    plt.show()

def main():
    file_path = 'ProteinSample.csv' #I got the training set and copied it to another file under this name
    df = pd.read_csv(file_path)

    df_numeric = df.select_dtypes(include=[np.number])

    if df_numeric.empty:
        raise ValueError("No numeric data found in the CSV file.")

    scaler = StandardScaler()
    data = scaler.fit_transform(df_numeric.values.T)  #Transposes to get samples as rows

    #Creates and calculates MST
    G = create_graph(data)
    mst = nx.minimum_spanning_tree(G)

    mst_edges = list(mst.edges(data=True))
    
    #Prints MST edges to screen
    print("MST for Samples:")
    for edge in mst_edges:
        print(f"Edge: {edge[0]} connects to {edge[1]} (Dist: {edge[2]['weight']:.2f})")

    plot_graph(G, mst_edges)

if __name__ == '__main__':
    main()
