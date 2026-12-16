from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier

from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.feature_selection import RFE

import numpy as np

data = load_breast_cancer()
X = data.data
y = data.target

print("Número de características originales:", X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc_original = accuracy_score(y_test, y_pred)

print("Accuracy con todas las características:", acc_original)

filtro = SelectKBest(score_func=f_classif, k=10)

X_train_filter = filtro.fit_transform(X_train, y_train)
X_test_filter = filtro.transform(X_test)

print("Características después del filtro:", X_train_filter.shape[1])

model_filter = RandomForestClassifier(random_state=42)
model_filter.fit(X_train_filter, y_train)

y_pred_filter = model_filter.predict(X_test_filter)
acc_filter = accuracy_score(y_test, y_pred_filter)

print("Accuracy después del método de filtro:", acc_filter)

wrapper = RFE(
    estimator=RandomForestClassifier(random_state=42),
    n_features_to_select=5
)

X_train_hybrid = wrapper.fit_transform(X_train_filter, y_train)
X_test_hybrid = wrapper.transform(X_test_filter)

print("Características después del híbrido:", X_train_hybrid.shape[1])

model_hybrid = RandomForestClassifier(random_state=42)
model_hybrid.fit(X_train_hybrid, y_train)

y_pred_hybrid = model_hybrid.predict(X_test_hybrid)
acc_hybrid = accuracy_score(y_test, y_pred_hybrid)

print("Accuracy después del método híbrido:", acc_hybrid)
