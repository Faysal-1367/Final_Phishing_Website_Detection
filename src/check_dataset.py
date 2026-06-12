import pandas as pd

# -------------------------
# Load PhishTank
# -------------------------

phish = pd.read_csv(
    "dataset/PhishTank_2026.csv"
)

phish = phish[["URL"]]

phish["label"] = 0


# -------------------------
# Load Tranco
# -------------------------

tranco = pd.read_csv(
    "dataset/top-1m.csv",
    header=None,
    names=["rank", "domain"]
)

# PhishTank যত row আছে তত sample নিব
tranco = tranco.sample(
    n=len(phish),
    random_state=42
)

tranco["URL"] = "https://" + tranco["domain"]

tranco = tranco[["URL"]]

tranco["label"] = 1


# -------------------------
# Merge
# -------------------------

dataset = pd.concat(
    [phish, tranco],
    ignore_index=True
)

dataset = dataset.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


print(dataset.shape)

print(dataset["label"].value_counts())

dataset.to_csv(
    "dataset/final_dataset.csv",
    index=False
)

print("Saved -> dataset/final_dataset.csv")