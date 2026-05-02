import pickle

import numpy as np
from sklearn.ensemble import RandomForestClassifier


# Demo training data for the five fields used by the Flask form:
# glucose, urea, creatinine, pcv, wbc.
# Replace this with real CKD training data before using the app for real decisions.
X = np.array(
    [
        [90, 25, 0.9, 44, 7500],
        [105, 30, 1.0, 42, 8200],
        [115, 38, 1.1, 40, 9000],
        [140, 55, 1.8, 34, 9800],
        [170, 70, 2.6, 30, 11000],
        [220, 92, 4.1, 25, 13000],
    ]
)

y = np.array([0, 0, 0, 1, 1, 1])

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X, y)

with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Created model.pkl")
