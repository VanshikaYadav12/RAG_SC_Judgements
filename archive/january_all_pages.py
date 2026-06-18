# january_all_pages.py

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://indiankanoon.org"

links = set()

for page in range(0, 20):  # temporarily 20 pages

    url = (
        "https://indiankanoon.org/search/"
        "?formInput=doctypes:supremecourt "
        "fromdate:1-1-2025 "
        "todate:31-1-2025"
        f"&pagenum={page}"
    )

    print(f"Checking Page {page}")

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    page_links = 0

    for a in soup.find_all("a", href=True):

        href = a["href"]

        if "/doc/" in href:

            links.add(
                BASE_URL + href
            )

            page_links += 1

    print(
        f"Found {page_links} links"
    )

    if page_links == 0:
        break

print("\nTotal Unique Links:", len(links))
