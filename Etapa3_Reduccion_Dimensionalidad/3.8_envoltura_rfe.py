import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier
from sklearn.feature_selection import RFE
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target
X.shape

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
tree = DecisionTreeClassifier(random_state=42)

rfe = RFE(estimator=tree, n_features_to_select=10)
rfe.fit(X_train, y_train)

selected_features = X.columns[rfe.get_support()]
print("Características seleccionadas por RFE:")
print(selected_features)

X_train_rfe = rfe.transform(X_train)
X_test_rfe = rfe.transform(X_test)
X_train_rfe.shape
