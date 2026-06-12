import joblib
import pandas as pd

model = joblib.load(
    "models/random_forest.pkl"
)

df = pd.read_csv(
    "dataset/features_dataset.csv"
)

X = df.drop(
    "label",
    axis=1
)

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)