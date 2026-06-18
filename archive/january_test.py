import requests

url = "https://indiankanoon.org/search/?formInput=doctypes:supremecourt fromdate:1-1-2025 todate:31-1-2025"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

with open("january.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("January page saved")
