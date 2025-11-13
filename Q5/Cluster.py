import pandas as pd
import numpy as np
from scipy.sparse.csgraph import minimum_spanning_tree
from sklearn.neighbors import NearestNeighbors
import networkx as nx
import matplotlib.pyplot as plt

#Uses exact same file name taken from the canvas datasets
df = pd.read_csv('USPresidency.csv')  

#Excludes unnecessary columns
X = df.iloc[:, 1:-1].values  

#Calculates MST
distances = np.linalg.norm(X[:, np.newaxis] - X, axis=2)
mst = minimum_spanning_tree(distances)

mst_graph = nx.from_scipy_sparse_array(mst)

#Calculates k-NN Graph
k = 3 #2 didn't make a graph and 4 didn't showcase the clusters well  
nbrs = NearestNeighbors(n_neighbors=k).fit(X)
knn_indices = nbrs.kneighbors_graph(X).toarray()

knn_graph = nx.from_numpy_array(knn_indices)

#Removes any self-loops from the k-NN graph
knn_graph.remove_edges_from(nx.selfloop_edges(knn_graph))

#Identies edges that are apart of both graphs
mst_edges = set(mst_graph.edges())
knn_edges = set(knn_graph.edges())
common_edges = mst_edges.intersection(knn_edges)

#Outputs common edges to screen
print("Edges in both the MST and the k-NN graph:")
for edge in common_edges:
    print(edge)

plt.figure(figsize=(12, 6))

#Plots the MST and KNN respectively
plt.subplot(1, 2, 1)
pos_mst = nx.spring_layout(mst_graph)
nx.draw(mst_graph, pos_mst, with_labels=True, node_color='lightblue', edge_color='lightgreen', node_size=400, font_size=10)
plt.title("MST")

plt.subplot(1, 2, 2)
pos_knn = nx.spring_layout(knn_graph)
nx.draw(knn_graph, pos_knn, with_labels=True, node_color='pink', edge_color='red', node_size=350, font_size=10)
plt.title("k-NN Graph")

plt.tight_layout()
plt.show()
