import requests

url = "https://indiankanoon.org/browse/supremecourt/2025/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

with open("year_2025.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Saved year_2025.html")