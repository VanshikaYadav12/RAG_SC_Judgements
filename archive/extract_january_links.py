import requests
from bs4 import BeautifulSoup

BASE_URL = "https://indiankanoon.org"

url = "https://indiankanoon.org/search/?formInput=doctypes:supremecourt fromdate:1-1-2025 todate:31-1-2025"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

links = set()

for a in soup.find_all("a", href=True):

    href = a["href"]

    if "/doc/" in href:

        full_url = BASE_URL + href

        links.add(full_url)

print(f"Found {len(links)} judgments")

for link in links:
    print(link)
    