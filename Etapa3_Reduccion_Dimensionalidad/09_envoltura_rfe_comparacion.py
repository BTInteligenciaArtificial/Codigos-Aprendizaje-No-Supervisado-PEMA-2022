tree_full = DecisionTreeClassifier(random_state=42)
tree_full.fit(X_train, y_train)
pred_full = tree_full.predict(X_test)
acc_full = accuracy_score(y_test, pred_full)

tree_rfe = DecisionTreeClassifier(random_state=42)
tree_rfe.fit(X_train_rfe, y_train)
pred_rfe = tree_rfe.predict(X_test_rfe)
acc_rfe = accuracy_score(y_test, pred_rfe)

print("Exactitud con todas las características:", acc_full)
print("Exactitud con RFE:", acc_rfe)
