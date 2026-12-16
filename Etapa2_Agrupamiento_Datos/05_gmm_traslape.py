import numpy as np
import matplotlib.pyplot as plt
from sklearn.mixture import GaussianMixture
from sklearn.datasets import make_blobs
X, _ = make_blobs(
    n_samples=400,
    centers=3,
    cluster_std=2.5,
    random_state=42
)
plt.figure()
plt.scatter(X[:, 0], X[:, 1])
plt.title("Datos originales")
plt.xlabel("X1")
plt.ylabel("X2")
plt.grid(True)
plt.show()

gmm = GaussianMixture(n_components=3, random_state=42)
gmm.fit(X)
probs = gmm.predict_proba(X)
labels = np.argmax(probs, axis=1)
print(labels)

plt.figure()
plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.title("Clusters por probabilidad máxima (GMM)")
plt.xlabel("X1")
plt.ylabel("X2")
plt.grid(True)
plt.show()

plt.figure()
plt.scatter(X[:, 0], X[:, 1], c=probs[:, 0])
plt.colorbar(label="Probabilidad de pertenencia al Cluster 0")
plt.title("Momento 3: Traslape (GMM)")
plt.xlabel("X1")
plt.ylabel("X2")
plt.grid(True)
plt.show()

print("Probabilidades de pertenencia del primer punto:")
for i, p in enumerate(probs[0]):
    print(f"Cluster {i}: {p:.3f}")
