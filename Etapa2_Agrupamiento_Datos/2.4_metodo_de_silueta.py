import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples, silhouette_score

X, y = make_blobs(n_samples=300,
                  centers=4,
                  cluster_std=1.0,
                  random_state=42)
k = 4

kmeans = KMeans(n_clusters=k, random_state=42)
labels = kmeans.fit_predict(X)

silhouette_avg = silhouette_score(X, labels)
sample_silhouette_values = silhouette_samples(X, labels)

print("Silhouette Score promedio:", silhouette_avg)

fig, ax = plt.subplots(figsize=(8, 6))

y_lower = 10

for i in range(k):
    ith_cluster_silhouette_values = sample_silhouette_values[labels == i]
    ith_cluster_silhouette_values.sort()

    size_cluster_i = ith_cluster_silhouette_values.shape[0]
    y_upper = y_lower + size_cluster_i

    ax.fill_betweenx(np.arange(y_lower, y_upper),
                     0, ith_cluster_silhouette_values)

    ax.text(-0.05, y_lower + 0.5 * size_cluster_i, f"Cluster {i}")

    y_lower = y_upper + 10

ax.axvline(x=silhouette_avg, color="red", linestyle="--")

ax.set_title("Gráfico de Silueta para k = {}".format(k))
ax.set_xlabel("Coeficiente de Silueta")
ax.set_ylabel("Puntos por cluster")

plt.show()
