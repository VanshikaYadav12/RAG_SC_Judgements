import asyncio
import json
import re

import aiofiles
import httpx

from bs4 import BeautifulSoup
from urllib.parse import urljoin


# ==========================================
# CONFIG
# ==========================================

TEST_MODE = False
MAX_ACTS = 1065

MAX_CONCURRENT_SECTIONS = 20
ACT_DELAY_SECONDS = 1

ACTS_FILE = "app/data/acts_index.json"
OUTPUT_FILE = "app/data/acts_sections_async.jsonl"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

semaphore = asyncio.Semaphore(
    MAX_CONCURRENT_SECTIONS
)


# ==========================================
# HELPERS
# ==========================================

def clean_text(text):

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def extract_metadata(lines):

    chapter = ""
    section_number = ""
    section_title = ""

    try:

        for line in lines:

            if line.lower().startswith(
                "chapter"
            ):
                chapter = line
                break

        for line in lines:

            match = re.match(
                r"^(\d+[A-Za-z]*)\.\s+(.*)",
                line
            )

            if match:

                section_number = (
                    match.group(1)
                )

                section_title = (
                    match.group(2)
                )

                break

    except Exception:
        pass

    return (
        chapter,
        section_number,
        section_title
    )

async def fetch_html(
    client,
    url
):

    async with semaphore:

        response = await client.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        return response.text
    

async def extract_section_links(
    client,
    act_url
):

    try:

        html = await fetch_html(
            client,
            act_url
        )

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        base_url = (
            act_url.rsplit("/", 1)[0]
            + "/"
        )

        section_links = []

        for link in soup.find_all("a"):

            href = link.get("href")

            title = link.get_text(
                strip=True
            )

            if not href:
                continue

            if "http" in href:
                continue

            filename = (
                href.split("?")[0]
                .lower()
                .strip()
            )

            BAD_PAGES = {
                "a.php",
                "introduction.php",
                "preamble.php",
                "schedule.php",
                "index.php"
            }

            if filename in BAD_PAGES:
                continue

            if not re.match(
                r"^\d+[a-z]*\.php$",
                filename
            ):
                continue

            section_links.append(
                {
                    "title": title,
                    "url": urljoin(
                        base_url,
                        href
                    )
                }
            )

        return section_links

    except Exception as e:

        print(
            f"Failed Act: {act_url}"
        )

        print(e)

        return []
    
async def scrape_section(
    client,
    act_name,
    section
):

    try:

        html = await fetch_html(
            client,
            section["url"]
        )

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        text = soup.get_text(
            "\n",
            strip=True
        )

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        (
            chapter,
            section_number,
            section_title
        ) = extract_metadata(
            lines
        )

        return {

            "act_name":
                act_name,

            "chapter":
                chapter,

            "section_number":
                section_number,

            "section_title":
                section_title,

            "url":
                section["url"],

            "text":
                clean_text(text)
        }

    except Exception as e:

        print(
            f"Failed Section:"
            f" {section['url']}"
        )

        print(e)

        return None
    
async def scrape_act(
    client,
    act,
    processed_urls
):

    act_name = act["act_name"]

    print(
        f"\nProcessing: {act_name}"
    )

    section_links = (
        await extract_section_links(
            client,
            act["url"]
        )
    )

    print(
        f"Sections Found: "
        f"{len(section_links)}"
    )

    tasks = []

    for section in section_links:

        if (
            section["url"]
            in processed_urls
        ):
            continue

        tasks.append(
            scrape_section(
                client,
                act_name,
                section
            )
        )

    results = await asyncio.gather(
        *tasks,
        return_exceptions=True
    )

    records = []

    for result in results:

        if isinstance(
            result,
            dict
        ):
            records.append(
                result
            )

    await save_records(
        records
    )

    print(
        f"Saved: "
        f"{len(records)} sections"
    )

    return len(records)
    
async def save_records(records):

    if not records:
        return

    async with aiofiles.open(
        OUTPUT_FILE,
        "a",
        encoding="utf-8"
    ) as f:

        for record in records:

            await f.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                )
                + "\n"
            )



# ==========================================
# MAIN
# ==========================================

async def load_acts():

    with open(
        ACTS_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        acts = json.load(f)

    if TEST_MODE:
        acts = acts[:MAX_ACTS]

    return acts


async def load_processed_urls():

    processed_urls = set()

    try:

        async with aiofiles.open(
            OUTPUT_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            async for line in f:

                try:

                    record = json.loads(line)

                    processed_urls.add(
                        record["url"]
                    )

                except:
                    pass

    except FileNotFoundError:
        pass

    return processed_urls


async def main():

    acts = await load_acts()

    processed_urls = (
        await load_processed_urls()
    )

    total_saved = 0

    async with httpx.AsyncClient(
        headers=HEADERS
    ) as client:

        for idx, act in enumerate(
            acts,
            start=1
        ):

            print(
                f"\n[{idx}/{len(acts)}]"
            )

            saved = await scrape_act(
                client,
                act,
                processed_urls
            )

            total_saved += saved

            print(
                f"Sleeping "
                f"{ACT_DELAY_SECONDS}s..."
            )

            await asyncio.sleep(
                ACT_DELAY_SECONDS
            )

    print(
        "\nCompleted!"
    )

    print(
        f"Total Saved: "
        f"{total_saved}"
    )
if __name__ == "__main__":

    asyncio.run(
        main()
    )