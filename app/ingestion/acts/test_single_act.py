import requests

from bs4 import BeautifulSoup
from urllib.parse import urljoin

ACT_URL = (
    "https://www.advocatekhoj.com/library/bareacts/"
    "advocate/index.php?Title=Advocates Act, 1961"
)

BASE_URL = (
    "https://www.advocatekhoj.com/library/bareacts/advocate/"
)

response = requests.get(
    ACT_URL,
    timeout=30
)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

section_links = []

for link in soup.find_all("a"):

    href = link.get("href")

    title = link.get_text(
        strip=True
    )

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

    if href == "../index.php":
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

print(
    f"Total Sections Found: {len(section_links)}"
)

print("\nFirst 5:\n")

for section in section_links[:5]:

    print(section)