# get_month_urls.py

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://indiankanoon.org"

url = "https://indiankanoon.org/browse/supremecourt/2025/"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

soup = BeautifulSoup(response.text, "html.parser")

month_urls = []

for a in soup.find_all("a", href=True):

    href = a["href"]

    if "/search/?formInput=doctypes:supremecourt" in href:

        full_url = BASE_URL + href

        month_urls.append(full_url)

for url in month_urls:
    print(url)