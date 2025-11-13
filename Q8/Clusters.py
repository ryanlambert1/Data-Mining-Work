import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, DBSCAN, SpectralClustering, MeanShift
from sklearn.preprocessing import StandardScaler

def load_data(file_path):
    data = pd.read_excel(file_path)
    return data.iloc[:, 1:]  

def standardize_data(data):
    scaler = StandardScaler()
    return scaler.fit_transform(data)

def kmeans_clustering(data, n_clusters=3):
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(data)
    return labels

def dbscan_clustering(data, eps=0.5, min_samples=5):
    dbscan = DBSCAN(eps=eps, min_samples=min_samples)
    labels = dbscan.fit_predict(data)
    return labels

def spectral_clustering(data, n_clusters=3):
    spectral = SpectralClustering(n_clusters=n_clusters, affinity='nearest_neighbors', random_state=42)
    labels = spectral.fit_predict(data)
    return labels

def mean_shift_clustering(data):
    mean_shift = MeanShift()
    labels = mean_shift.fit_predict(data)
    return labels

def plot_clusters(data, labels, title):
    plt.scatter(data[:, 0], data[:, 1], c=labels, cmap='viridis', edgecolor='black', alpha=0.6)
    plt.title(title)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')

#The table summary is the more important showcase of their differences
def display_results(results):
    print("{:<25} {:<10} {:<30}".format("Clustering Algorithm", "Clusters", "Cluster Sizes"))
    print("-" * 65)
    for algorithm, (unique, counts) in results.items():
        count_dict = {int(label): int(count) for label, count in zip(unique, counts)}
        print(f"{algorithm:<25} {len(unique):<10} {list(count_dict.values())}")

def main():
    #Since USPresidency was used last time I decided to change again
    features = load_data('AlzheimersDisease.xls')
    features_scaled = standardize_data(features)

    plt.figure(figsize=(20, 12))

    results = {}

    #I kept these four types since they lead to the most different results
    #K-Means Clustering
    kmeans_labels = kmeans_clustering(features_scaled, n_clusters=3)
    plt.subplot(3, 2, 1)
    plot_clusters(features_scaled, kmeans_labels, 'K-Means Clustering')
    results['K-Means'] = np.unique(kmeans_labels, return_counts=True)

    #DBSCAN Clustering
    dbscan_labels = dbscan_clustering(features_scaled, eps=0.5, min_samples=5)
    plt.subplot(3, 2, 2)
    plot_clusters(features_scaled, dbscan_labels, 'DBSCAN Clustering')
    results['DBSCAN'] = np.unique(dbscan_labels, return_counts=True)

    #Spectral Clustering
    spectral_labels = spectral_clustering(features_scaled, n_clusters=3)
    plt.subplot(3, 2, 3)
    plot_clusters(features_scaled, spectral_labels, 'Spectral Clustering')
    results['Spectral'] = np.unique(spectral_labels, return_counts=True)

    #Mean Shift Clustering
    mean_shift_labels = mean_shift_clustering(features_scaled)
    plt.subplot(3, 2, 4)
    plot_clusters(features_scaled, mean_shift_labels, 'Mean Shift Clustering')
    results['Mean Shift'] = np.unique(mean_shift_labels, return_counts=True)

    plt.tight_layout()
    plt.show()

    display_results(results)

if __name__ == "__main__":
    main()
