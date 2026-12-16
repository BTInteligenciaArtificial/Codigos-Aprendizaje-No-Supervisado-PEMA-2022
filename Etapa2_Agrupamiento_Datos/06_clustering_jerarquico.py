import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from scipy.cluster.hierarchy import dendrogram, linkage

X, y = make_blobs(
    n_samples=25,
    centers=4,
    n_features=2,
    cluster_std=0.5,
    random_state=42
)
from sklearn.preprocessing import StandardScaler

X_scaled = StandardScaler().fit_transform(X)
Z = linkage(X_scaled, method='ward')

plt.figure(figsize=(8, 5))
dendrogram(Z)

plt.title("Dendrograma - Clustering Jerárquico")
plt.xlabel("Índice de la muestra")
plt.ylabel("Distancia")

plt.show()
