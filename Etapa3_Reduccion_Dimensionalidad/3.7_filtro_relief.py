from skrebate import ReliefF

relief = ReliefF(n_neighbors=100, n_features_to_select=10)
relief.fit(X.values, y)

top_features_idx = relief.top_features_[:10]

selected_features_relief = X.columns[top_features_idx]

X_relief_selected = X[selected_features_relief]

print(selected_features_relief)
print(X_relief_selected.shape)
