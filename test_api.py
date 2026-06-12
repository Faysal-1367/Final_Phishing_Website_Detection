import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "url": "http://192.168.1.1/login"
}

response = requests.post(
    url,
    json=data
)

print(response.json())