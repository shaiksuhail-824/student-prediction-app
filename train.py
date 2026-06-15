from sklearn.linear_model import LogisticRegression
import numpy as np
import pickle

# Marks
X = np.array([
    [10],
    [20],
    [30],
    [40],
    [50],
    [60],
    [70],
    [80],
    [90]
])

# 0 = Fail, 1 = Pass
y = np.array([
    0,
    0,
    0,
    1,
    1,
    1,
    1,
    1,
    1
])

model = LogisticRegression()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved as model.pkl")