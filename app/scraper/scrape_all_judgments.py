import json
import os
import requests

from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Create folder if it doesn't exist
os.makedirs("judgements", exist_ok=True)

# Read URL file
with open(
    "data/all_judgment_urls.json",
    "r",
    encoding="utf-8"
) as f:

    data = json.load(f)

# Take only first 10 URLs
sample_urls = data

print(f"Processing {len(sample_urls)} judgments...")

for index, item in enumerate(sample_urls, start=1):

    url = item["url"]

    try:

        print(f"[{index}/{len(sample_urls)}] Downloading: {url}")

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=30
        )
        if response.status_code != 200:
            print(f"Failed: {url}")
            continue

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        judgment_div = soup.find(
            "div",
            class_="judgments"
        )

        if judgment_div is None:

            print("Judgment text not found")
            continue

        text = judgment_div.get_text(
            separator="\n",
            strip=True
        )

        # Extract document id from URL
        doc_id = url.strip("/").split("/")[-1]

        file_path = f"judgements/{doc_id}.txt"

        if os.path.exists(file_path):
            print(f"Skipping: {doc_id}")
            continue

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(text)

            print(f"Saved: {file_path}")
    except Exception as e:

        print(f"Error: {e}")

print("\nDone!")

