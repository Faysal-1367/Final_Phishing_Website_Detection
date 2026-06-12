import pandas as pd

from feature_extraction import extract_features

df = pd.read_csv(
    "dataset/final_dataset.csv"
)

X = []

for url in df["URL"]:

    X.append(
        extract_features(url)
    )

X = pd.DataFrame(X)

X["label"] = df["label"]

print(X.head())

print(X.shape)

X.to_csv(
    "dataset/features_dataset.csv",
    index=False
)

print("Saved -> dataset/features_dataset.csv")