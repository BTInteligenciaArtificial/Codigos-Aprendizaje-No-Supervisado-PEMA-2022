import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(n_samples=400, centers=[(1,0), (4,3), (2,4),(3,2)],
                  cluster_std=0.3, random_state=42)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
plt.figure(figsize=(6,5))
plt.scatter(X[:,0], X[:,1], s=60)
plt.title("Datos originales")
plt.xlabel("X1"); plt.ylabel("X2")
plt.show()
