from sklearn.feature_selection import mutual_info_classif

selector_mi = SelectKBest(score_func=mutual_info_classif, k=10)
X_mi = selector_mi.fit_transform(X, y)

selected_features_mi = X.loc[:, selector_mi.get_support()]
print(selected_features_mi.columns)
print(selected_features_mi.shape)
