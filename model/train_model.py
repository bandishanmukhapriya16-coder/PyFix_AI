
import pandas as pd
import pickle
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline

# Load dataset
df = pd.read_csv("data/error_dataset.csv")

# Remove empty records
df = df.dropna(subset=["error_message", "error_type"])

# Prepare input and output
X = df["error_message"].astype(str)
y = df["error_type"].astype(str)

# Create machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2)
    )),
    ("classifier", LinearSVC())
])

# Train model using the complete dataset
model.fit(X, y)

# Create model folder if it doesn't exist
os.makedirs("model", exist_ok=True)

# Save trained model
with open("model/pyfix_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Training completed successfully!")
print("Total records:", len(df))
print("Error categories:", y.nunique())
print("Model saved successfully!")
