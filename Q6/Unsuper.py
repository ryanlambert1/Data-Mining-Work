import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import networkx as nx

#Uses exact same file name taken from the canvas datasets
df = pd.read_csv('USPresidency.csv')

X = df.iloc[:, 1:-1].values  

#Since Q5 had 3 clusters, I used 3 here as well
n_clusters = 3 

#K-means clustering used
kmeans = KMeans(n_clusters=n_clusters, random_state=42)
df['Cluster'] = kmeans.fit_predict(X)

G = nx.Graph()

for i in range(len(df)):
    G.add_node(i, cluster=df['Cluster'][i])
    
#Pieces the clusters together
for i in range(len(df)):
    for j in range(i + 1, len(df)):
        if df['Cluster'][i] == df['Cluster'][j]:  
            G.add_edge(i, j)

plt.figure(figsize=(12, 6))
pos = nx.spring_layout(G)
colors = [df['Cluster'][node] for node in G.nodes()]
                                                     #First was very hard to see
nx.draw(G, pos, with_labels=True, node_color=colors, cmap=plt.get_cmap('Set2'), node_size=175, font_size=8)
plt.grid(True)
plt.show()
