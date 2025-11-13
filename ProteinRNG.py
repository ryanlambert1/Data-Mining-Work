import pandas as pd
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

def rng_graph(data):
    G = nx.Graph()
    num_proteins = data.shape[1]


    G.add_nodes_from(range(num_proteins))

    #Add weighted edges
    for i in range(num_proteins):
        for j in range(i + 1, num_proteins):
            distance = euclidean_distance(data[:, i], data[:, j])
            is_r_n = True
            for k in range(num_proteins):
                if k != i and k != j:
                    d_ik = euclidean_distance(data[:, i], data[:, k])
                    d_jk = euclidean_distance(data[:, j], data[:, k])
                    if d_ik < distance and d_jk < distance:
                        is_r_n = False
                        break
            if is_r_n:
                G.add_edge(i, j, weight=distance)
    
    return G

def plot_graph(G, rng_edges):
    pos = nx.spring_layout(G) 
    plt.figure(figsize=(12, 12))
    
    #Draws all nodes and edges
    nx.draw_networkx_nodes(G, pos, node_size=200)
    nx.draw_networkx_edges(G, pos, edgelist=rng_edges, edge_color='y', width=3)
    nx.draw_networkx_labels(G, pos, font_size=10, font_color='black', font_family='sans-serif')
    
    plt.title("RNG for Proteins")
    plt.show()

def main():
    file_path = 'ProteinSample.csv'  #I got the training set and copied it to another file under this name
    df = pd.read_csv(file_path)

    #Drops non-numeric columns
    df_numeric = df.select_dtypes(include=[np.number])

    if df_numeric.empty:
        raise ValueError("No numeric data found in the CSV file.")

    #Normalizes data 
    scaler = StandardScaler()
    data = scaler.fit_transform(df_numeric.values.T)  

    G = rng_graph(data)
    rng_edges = list(G.edges(data=True))
    
    #Prints RNG edges
    print("RNG for Proteins:")
    for edge in rng_edges:
        print(f"Edge: {edge[0]} - {edge[1]} (Distance: {edge[2]['weight']:.2f})")

    #Plots RNG
    plot_graph(G, rng_edges)

if __name__ == '__main__':
    main()

