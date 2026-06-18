# test_browse.py

import requests

url = "https://indiankanoon.org/browse/supremecourt/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

with open("browse.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Saved browse.html")