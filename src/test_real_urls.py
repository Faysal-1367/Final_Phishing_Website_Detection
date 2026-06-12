import joblib
import pandas as pd

from feature_extraction import extract_features

model = joblib.load(
    "models/random_forest.pkl"
)

urls = [

    "https://google.com",

    "https://facebook.com",

    "https://microsoft.com",

    "https://amazon.com",

    "https://paypal.com",

    "http://192.168.1.1/login",

    "http://paypal-login-security-update.com",

    "http://secure-bank-verify-account.com",

    "https://verify-account-banking.net",

    "https://secure-login-paypal.xyz"

]

for url in urls:

    features = pd.DataFrame(
        [extract_features(url)]
    )

    prediction = model.predict(
        features
    )[0]

    result = (
        "Legitimate"
        if prediction == 1
        else "Phishing"
    )

    print(url)
    print("Prediction:", result)
    print("-" * 40)