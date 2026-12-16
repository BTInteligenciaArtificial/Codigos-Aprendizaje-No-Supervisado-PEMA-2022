from sklearn.feature_selection import VarianceThreshold
selector_var = VarianceThreshold(threshold=0.01)
X_var = selector_var.fit_transform(X)
print(X_var.shape)
selected_features_var = X.columns[selector_var.get_support()]
selected_features_var
