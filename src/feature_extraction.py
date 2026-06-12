from urllib.parse import urlparse
import pandas as pd
import re


def extract_features(url):

    parsed = urlparse(str(url))

    domain = parsed.netloc

    features = {}

    # Basic URL Features
    features["url_length"] = len(url)

    features["domain_length"] = len(domain)

    features["https"] = 1 if parsed.scheme == "https" else 0

    features["num_dots"] = url.count(".")

    features["num_hyphens"] = url.count("-")

    features["num_digits"] = sum(c.isdigit() for c in url)

    # Special Characters
    features["num_special_chars"] = len(
        re.findall(r"[@_!#$%^&*()<>?/\\|}{~:=]", url)
    )

    # IP Address Check
    ip_pattern = r"^\d{1,3}(\.\d{1,3}){3}$"

    features["has_ip"] = (
        1 if re.match(ip_pattern, domain) else 0
    )

    # Subdomains
    features["subdomain_count"] = max(
        0,
        len(domain.split(".")) - 2
    )
    # TLD Length
    tld = domain.split(".")[-1] if "." in domain else ""

    features["tld_length"] = len(tld)

# Domain contains digits

    features["domain_has_digits"] = (
    1 if any(ch.isdigit() for ch in domain) else 0
)
    # Suspicious Words
    suspicious_words = [
        "login",
        "secure",
        "verify",
        "update",
        "bank",
        "account",
        "signin",
        "paypal",
        "wallet",
        "crypto",
        "payment"
    ]
    url_lower = url.lower()
    features["suspicious_score"] = sum(
    word in url_lower
    for word in suspicious_words
)
    for word in suspicious_words:

        features[f"has_{word}"] = (
            1 if word in url_lower else 0
        )

    return features