import requests
import json

from bs4 import BeautifulSoup
from urllib.parse import urljoin

ACT_NAME = "Advocates Act, 1961"

ACT_URL = (
    "https://www.advocatekhoj.com/library/bareacts/"
    "advocate/index.php?Title=Advocates Act, 1961"
)

BASE_URL = (
    "https://www.advocatekhoj.com/library/bareacts/advocate/"
)

response = requests.get(ACT_URL)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

section_links = []

for link in soup.find_all("a"):

    href = link.get("href")
    title = link.get_text(strip=True)

    if not href:
        continue

    if ".php?Title=" not in href:
        continue

    if href.startswith(
        (
            "introduction",
            "preamble",
            "schedule"
        )
    ):
        continue

    section_links.append(
        {
            "section_title": title,
            "url": urljoin(
                BASE_URL,
                href
            )
        }
    )

records = []

for i, section in enumerate(section_links):

    try:

        html = requests.get(
            section["url"],
            timeout=30
        ).text

        page = BeautifulSoup(
            html,
            "html.parser"
        )

        text = page.get_text(
            "\n",
            strip=True
        )

        record = {
            "act_name": ACT_NAME,
            "section_title": section["section_title"],
            "url": section["url"],
            "text": text
        }

        records.append(record)

        print(
            f"[{i+1}/{len(section_links)}] "
            f"{section['section_title']}"
        )

    except Exception as e:

        print(
            f"Failed: {section['url']}"
        )

        print(e)

with open(
    "app/data/sample_advocates_act.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        records,
        f,
        ensure_ascii=False,
        indent=2
    )

print(
    f"\nSaved {len(records)} sections"
)