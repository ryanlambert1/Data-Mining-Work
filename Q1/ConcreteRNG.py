import pandas as pd
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import time

#Same dissimilarity measure as Part 2 (Euclidean Distance)
def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

def rng_graph(data):
    G = nx.Graph()
    num_samples = data.shape[0]

    G.add_nodes_from(range(num_samples))

    for i in range(num_samples):
        for j in range(i + 1, num_samples):
            distance = euclidean_distance(data[i, :], data[j, :])
            is_r_n = True
            for k in range(num_samples):
                if k != i and k != j:
                    d_ik = euclidean_distance(data[i, :], data[k, :])
                    d_jk = euclidean_distance(data[j, :], data[k, :])
                    if d_ik < distance and d_jk < distance:
                        is_r_n = False
                        break
            if is_r_n:
                G.add_edge(i, j, weight=distance)
    
    return G

def plot_graph(G):
    pos = nx.spring_layout(G)
    plt.figure(figsize=(12, 12))
    
    #Makes the nodes and edges for the ouptut graph
    nx.draw_networkx_nodes(G, pos, node_size=180)
    nx.draw_networkx_edges(G, pos, edge_color='red', width=1)
    nx.draw_networkx_labels(G, pos, font_size=8, font_color='black', font_family='sans-serif')
    
    plt.title("Concrete RNG")
    plt.show()

def main():
    #Uses the exact same name from the datasets canvas tab
    file_path = 'Concrete_Data.xls'  
    df = pd.read_excel(file_path)

    df_numeric = df.select_dtypes(include=[np.number])
    if df_numeric.empty:
        raise ValueError("No proper data found in the file.")

    #Uses only the first 300 rows
    #300 rows took about 20 seconds, whereas 500 rows took 3mins
    df_numeric = df_numeric.iloc[:300]

    scaler = StandardScaler()
    data = scaler.fit_transform(df_numeric.values)

    #Times how long it takes to calculate since the assignment spec suggested it
    start_time = time.time()
    G = rng_graph(data)
    end_time = time.time()
    
    print(f"Calculating the RNG took {end_time - start_time:.2f} seconds.")

    plot_graph(G)

if __name__ == '__main__':
    main()
