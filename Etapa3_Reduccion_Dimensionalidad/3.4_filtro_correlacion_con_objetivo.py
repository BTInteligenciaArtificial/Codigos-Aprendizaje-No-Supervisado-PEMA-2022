import pandas as pd

y_series = pd.Series(y, name='target')
corr_target = X.apply(lambda col: col.corr(y_series))

corr_df = pd.DataFrame({
    'Feature': X.columns,
    'Correlation': corr_target
}).sort_values(by='Correlation', key=abs, ascending=False)

top_k = 10
selected_features = corr_df['Feature'].head(top_k)
X_corr_selected = X[selected_features]
print(X_corr_selected.columns)
print(X_corr_selected.shape)
