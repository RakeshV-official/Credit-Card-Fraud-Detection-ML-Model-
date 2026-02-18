import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

data = {
    "amount": [100, 2000, 150, 5000, 120, 7000],
    "location_diff": [0, 1, 0, 1, 0, 1],
    "large_purchase": [0, 1, 0, 1, 0, 1],
    "fraud": [0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[["amount", "location_diff", "large_purchase"]]
y = df["fraud"]

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))
    