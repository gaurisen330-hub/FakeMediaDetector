import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Sample dataset (later real dataset use karenge)
data = {
    "text": [
        "Government announces new scheme for students",
        "Aliens attacked Earth last night",
        "India wins cricket match",
        "Corona virus is a myth spread by media"
    ],
    "label": [1, 0, 1, 0]  # 1 = REAL, 0 = FAKE
}

df = pd.DataFrame(data)

X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X_vec, y)

joblib.dump(model, "models/model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("Model trained successfully")