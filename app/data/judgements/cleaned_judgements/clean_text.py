import os
import re

INPUT_FOLDER = "judgements"
OUTPUT_FOLDER = "cleaned_judgements"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

REMOVE_PATTERNS = [
    r"Signature Not Verified",
    r"Digitally signed by",
    r"Reason:",
    r"\[Cites.*?\]",
]

files = [
    f for f in os.listdir(INPUT_FOLDER)
    if f.endswith(".txt")
]

print(f"Found {len(files)} files")

for index, filename in enumerate(files, start=1):

    input_path = os.path.join(
        INPUT_FOLDER,
        filename
    )

    output_path = os.path.join(
        OUTPUT_FOLDER,
        filename
    )

    with open(
        input_path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    for pattern in REMOVE_PATTERNS:

        text = re.sub(
            pattern,
            "",
            text,
            flags=re.DOTALL
        )

    text = re.sub(
        r"\n\s*\n",
        "\n",
        text
    )

    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(text)

    if index % 100 == 0:

        print(
            f"Processed {index}/{len(files)}"
        )

print("\nCleaning Complete")

