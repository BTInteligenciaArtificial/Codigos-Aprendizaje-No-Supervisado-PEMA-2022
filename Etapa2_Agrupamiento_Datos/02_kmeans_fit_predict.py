from sklearn.cluster import KMeans
kmeans = KMeans(n_clusters=4, random_state=4)
labels = kmeans.fit_predict(X_scaled)
print(labels)

plt.figure(figsize=(8, 6))
plt.scatter(X[:,0], X[:,1],
            c=labels, cmap='viridis', s=60, alpha=0.7)
centers = kmeans.cluster_centers_
centers_unscaled = scaler.inverse_transform(centers)
plt.scatter(centers_unscaled[:, 0], centers_unscaled[:, 1],
            c='red', s=200, marker='X', label='Centroides')

plt.title('K-Means')
plt.xlabel('X1')
plt.ylabel('X2')
plt.legend()
plt.grid(True)
plt.show()
