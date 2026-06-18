import json
import os

with open(
    "data/all_judgment_urls.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

missing = []

for item in data:

    url = item["url"]

    doc_id = url.rstrip("/").split("/")[-1]

    file_path = f"judgements/{doc_id}.txt"

    if not os.path.exists(file_path):
        missing.append(url)

print(f"Missing Files: {len(missing)}")

with open(
    "missing_urls.txt",
    "w",
    encoding="utf-8"
) as f:

    for url in missing:
        f.write(url + "\n")

print("missing_urls.txt created")