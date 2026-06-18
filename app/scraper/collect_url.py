import requests
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "https://indiankanoon.org"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

all_urls = []

years = [2025, 2026]

month_days = {
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}

for year in years:

    print(f"\n{'=' * 50}")
    print(f"Processing Year: {year}")
    print(f"{'=' * 50}")

    for month in range(1, 13):

        start_date = f"1-{month}-{year}"
        end_date = f"{month_days[month]}-{month}-{year}"

        print(f"\nMonth: {month}")

        page = 0

        while True:

            url = (
                "https://indiankanoon.org/search/"
                f"?formInput=doctypes:supremecourt "
                f"fromdate:{start_date} "
                f"todate:{end_date}"
                f"&pagenum={page}"
            )

            print(f"  Checking Page {page}")

            try:

                response = requests.get(
                    url,
                    headers=HEADERS,
                    timeout=30
                )

                soup = BeautifulSoup(
                    response.text,
                    "html.parser"
                )

                page_links = []

                for a in soup.find_all("a", href=True):

                    href = a["href"]

                    if "/doc/" in href:

                        full_url = BASE_URL + href

                        page_links.append(full_url)

                page_links = list(set(page_links))

                if len(page_links) == 0:
                    print("  No more pages found")
                    break

                for link in page_links:

                    all_urls.append({
                        "year": year,
                        "month": month,
                        "url": link
                    })

                print(f"  Found {len(page_links)} links")

                page += 1

                time.sleep(1)

            except Exception as e:

                print(f"Error: {e}")
                break

print("\n" + "=" * 50)
print(f"Total URLs Collected: {len(all_urls)}")
print("=" * 50)

with open(
    "all_judgment_urls.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        all_urls,
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nSaved to all_judgment_urls.json")

