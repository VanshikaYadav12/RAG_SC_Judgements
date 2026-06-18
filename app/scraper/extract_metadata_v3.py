import json
import os
import re

JUDGEMENTS_FOLDER = "judgements"

OUTPUT_FILE = "data/metadata_v3.json"

metadata = []

files = [
    f for f in os.listdir(JUDGEMENTS_FOLDER)
    if f.endswith(".txt")
]

print(f"Processing {len(files)} files...")

for index, filename in enumerate(files, start=1):

    doc_id = filename.replace(".txt", "")

    path = os.path.join(
        JUDGEMENTS_FOLDER,
        filename
    )

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    court = None
    title = None
    judgment_date = None
    author = None
    bench = None
    petitioner = None
    respondent = None
    citations_count = 0
    year = None
    month = None

    # Court
    if len(lines) > 5:
        court = lines[5]

    # Title
    if len(lines) > 6:
        title = lines[6]

    # Date
    date_match = re.search(
        r"on (\d{1,2} .*?, \d{4})",
        title or ""
    )

    if date_match:
        judgment_date = date_match.group(1)

    # Year
    year_match = re.search(
        r"(\d{4})$",
        judgment_date or ""
    )

    if year_match:
        year = int(year_match.group(1))

    # Month
    months = {
        "January":1,
        "February":2,
        "March":3,
        "April":4,
        "May":5,
        "June":6,
        "July":7,
        "August":8,
        "September":9,
        "October":10,
        "November":11,
        "December":12
    }

    if judgment_date:
        for name, number in months.items():
            if name in judgment_date:
                month = number
                break

    # Citations
    citation_match = re.search(
        r"\[Cites\s*(\d+)",
        text
    )

    if citation_match:
        citations_count = int(
            citation_match.group(1)
        )

    # Author
    author_match = re.search(
        r"Author:\s*\n(.*?)\n",
        text,
        re.DOTALL
    )

    if author_match:
        author = author_match.group(1).strip()

    # Bench
    bench_match = re.search(
        r"Bench:\s*\n(.*?)\n",
        text,
        re.DOTALL
    )

    if bench_match:
        bench = bench_match.group(1).strip()

    # Petitioner / Appellant
    for line in lines:

        if (
            "PETITIONER" in line
            or "APPELLANT" in line
        ):
            petitioner = (
                line.split("...")[0]
                .replace("….", "")
                .strip()
            )
            break

    # Respondent
    for line in lines:

        if (
            "RESPONDENT" in line
            or "RESPONDENTS" in line
        ):
            respondent = (
                line.split("...")[0]
                .replace("….", "")
                .strip()
            )
            break

    metadata.append({

        "doc_id": doc_id,

        "court": court,

        "title": title,

        "judgment_date":
            judgment_date,

        "year":
            year,

        "month":
            month,

        "author":
            author,

        "bench":
            bench,

        "petitioner":
            petitioner,

        "respondent":
            respondent,

        "citations_count":
            citations_count,

        "url":
            f"https://indiankanoon.org/doc/{doc_id}/"
    })

    if index % 100 == 0:

        print(
            f"Processed {index}/{len(files)}"
        )

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        metadata,
        f,
        indent=2,
        ensure_ascii=False
    )

print(
    f"\nSaved {len(metadata)} records"
)