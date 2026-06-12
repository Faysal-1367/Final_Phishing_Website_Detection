import pandas as pd

# Load dataset
df = pd.read_csv(
    "dataset/PhiUSIIL_Phishing_URL_Dataset.csv"
)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nLabel Count:")
print(df["label"].value_counts())

print("\nFirst 5 Rows:")
print(df.head())