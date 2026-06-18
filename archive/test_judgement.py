
import requests

url = "https://indiankanoon.org/doc/36617864/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("Status:", response.status_code)

with open(
    "judgment.html",
    "w",
    encoding="utf-8"
) as f:
    f.write(response.text)

print("Saved judgment.html")

