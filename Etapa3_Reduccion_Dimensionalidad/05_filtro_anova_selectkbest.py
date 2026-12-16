from sklearn.feature_selection import SelectKBest, f_classif

selector_anova = SelectKBest(score_func=f_classif, k=10)
X_anova = selector_anova.fit_transform(X, y)

selected_features_anova = X.loc[:, selector_anova.get_support()]
print(selected_features_anova.columns)
print(selected_features_anova.shape)
