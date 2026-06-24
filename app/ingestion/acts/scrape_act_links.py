# app/ingestion/acts/scrape_act_links.py

import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://www.advocatekhoj.com/library/bareacts/"

response = requests.get(BASE_URL)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

acts = []

for a in soup.find_all("a"):

    title = a.get_text(strip=True)

    href = a.get("href")

    if not href:
        continue

    if "index.php?Title=" not in href:
        continue

    acts.append(
        {
            "act_name": title,
            "url": urljoin(
                BASE_URL,
                href
            )
        }
    )

unique = {}

for act in acts:
    unique[act["url"]] = act

acts = list(unique.values())

print(
    f"Total Acts Found: {len(acts)}"
)

with open(
    "app/data/acts_index.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        acts,
        f,
        ensure_ascii=False,
        indent=2
    )

print(
    "Saved acts_index.json"
)

print("\nSample:")

for act in acts[:5]:
    print(act)