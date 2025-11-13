import pandas as pd
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

def create_graph(data):
    G = nx.Graph()
    num_proteins = data.shape[1] #Rows/Proteins

    G.add_nodes_from(range(num_proteins))

    #Adds weighted edges
    for i in range(num_proteins):
        for j in range(i + 1, num_proteins):
            distance = euclidean_distance(data[:, i], data[:, j])
            G.add_edge(i, j, weight=distance)
    
    return G

def plot_graph(G, mst_edges):
    pos = nx.spring_layout(G)  
    plt.figure(figsize=(12, 12))
    
    #Draw entire graphs nodes and edges
    nx.draw_networkx_nodes(G, pos, node_size=200)
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='lightgray')

    #Draw only the MST's edges and labels
    nx.draw_networkx_edges(G, pos, edgelist=mst_edges, edge_color='y', width=3)
    nx.draw_networkx_labels(G, pos, font_size=10, font_color='black', font_family='sans-serif')
    
    plt.title("MST for Proteins")
    plt.show()

def main():
    file_path = 'ProteinSample.csv'  #I got the training set and copied it to another file under this name
    df = pd.read_csv(file_path)

    #Normalizes the data for better comparison
    scaler = StandardScaler()
    data = scaler.fit_transform(df.iloc[:, 1:].values.T) 

    #Creates and calculates MST
    G = create_graph(data)
    mst = nx.minimum_spanning_tree(G)

    mst_edges = list(mst.edges(data=True))
    
    #Prints MST edges
    print("MST for Proteins:")
    for edge in mst_edges:
        print(f"Edge: {edge[0]} ~ {edge[1]} (Dist: {edge[2]['weight']:.2f})")

    plot_graph(G, mst_edges)

if __name__ == '__main__':
    main()
