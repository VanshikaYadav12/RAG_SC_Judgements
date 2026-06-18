import os
import time
import requests

from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

session = requests.Session()
session.headers.update(HEADERS)

with open(
    "missing_urls.txt",
    "r",
    encoding="utf-8"
) as f:

    urls = [line.strip() for line in f if line.strip()]

print(f"Retrying {len(urls)} URLs...\n")

success = 0
failed = 0

for index, url in enumerate(urls, start=1):

    doc_id = url.rstrip("/").split("/")[-1]

    file_path = f"judgements/{doc_id}.txt"

    if os.path.exists(file_path):
        continue

    print(f"[{index}/{len(urls)}] {doc_id}")

    downloaded = False

    for attempt in range(3):

        try:

            response = session.get(
                url,
                timeout=60
            )

            if response.status_code != 200:

                print(
                    f"Status Code: {response.status_code}"
                )

                time.sleep(5)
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

                print(
                    "Judgment not found"
                )

                time.sleep(5)
                continue

            text = judgment_div.get_text(
                separator="\n",
                strip=True
            )

            with open(
                file_path,
                "w",
                encoding="utf-8"
            ) as f:

                f.write(text)

            success += 1
            downloaded = True

            print("Saved")

            break

        except Exception as e:

            print(
                f"Attempt {attempt+1}: {e}"
            )

            time.sleep(5)

    if not downloaded:

        failed += 1

    # Prevent rate limiting
    time.sleep(2)

print("\n====================")
print(f"Success : {success}")
print(f"Failed  : {failed}")
print("====================")
