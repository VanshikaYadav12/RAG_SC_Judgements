import os
import json

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

TEXT_FOLDER = "cleaned_judgements"

METADATA_FILE = "data/metadata_v3.json"

OUTPUT_FILE = "data/chunks.json"

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=300
)

# Load metadata
with open(
    METADATA_FILE,
    "r",
    encoding="utf-8"
) as f:

    metadata_data = json.load(f)

metadata_lookup = {}

for item in metadata_data:

    metadata_lookup[
        item["doc_id"]
    ] = item

all_chunks = []

files = [
    f for f in os.listdir(TEXT_FOLDER)
    if f.endswith(".txt")
]

print(f"Found {len(files)} files")

for index, filename in enumerate(
    files,
    start=1
):

    doc_id = filename.replace(
        ".txt",
        ""
    )

    file_path = os.path.join(
        TEXT_FOLDER,
        filename
    )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    chunks = splitter.split_text(text)

    metadata = metadata_lookup.get(
        doc_id,
        {}
    )

    for chunk_num, chunk in enumerate(
        chunks,
        start=1
    ):

        chunk_record = {

    "chunk_id":
        f"{doc_id}_{chunk_num}",

    "doc_id":
        doc_id,

    "court":
        metadata.get("court"),

    "title":
        metadata.get("title"),

    "judgment_date":
        metadata.get(
            "judgment_date"
        ),

    "year":
        metadata.get(
            "year"
        ),

    "month":
        metadata.get(
            "month"
        ),

    "author":
        metadata.get(
            "author"
        ),

    "bench":
        metadata.get(
            "bench"
        ),

    "petitioner":
        metadata.get(
            "petitioner"
        ),

    "respondent":
        metadata.get(
            "respondent"
        ),

    "citations_count":
        metadata.get(
            "citations_count"
        ),

    "url":
        metadata.get(
            "url"
        ),

    "text":
        chunk
}

        all_chunks.append(
            chunk_record
        )

    if index % 100 == 0:

        print(
            f"Processed {index}/{len(files)}"
        )

print(
    f"\nTotal Chunks: {len(all_chunks)}"
)

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        all_chunks,
        f,
        ensure_ascii=False,
        indent=2
    )

print(
    f"\nSaved to {OUTPUT_FILE}"
)