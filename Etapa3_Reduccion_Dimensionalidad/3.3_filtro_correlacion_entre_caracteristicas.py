import numpy as np
corr_matrix = X.corr().abs()

upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
to_drop = [column for column in upper.columns if any(upper[column] > 0.9)]
selected_features_corr = X.drop(columns=to_drop)
print(to_drop)
print(selected_features_corr.columns)
print(selected_features_corr.shape)
