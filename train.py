import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

# Sample dataset
data = {
    "amount": [100, 5000, 200, 7000, 150, 9000, 250, 10000],
    "location_change": [0, 1, 0, 1, 0, 1, 0, 1],
    "large_transaction": [0, 1, 0, 1, 0, 1, 0, 1],
    "fraud": [0, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[["amount", "location_change", "large_transaction"]]
y = df["fraud"]

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved successfully.")
