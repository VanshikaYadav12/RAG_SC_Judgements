from bs4 import BeautifulSoup

with open(
    "judgment.html",
    "r",
    encoding="utf-8"
) as f:
    soup = BeautifulSoup(
        f,
        "html.parser"
    )

judgment_div = soup.find(
    "div",
    class_="judgments"
)

if judgment_div:

    text = judgment_div.get_text(
        separator="\n",
        strip=True
    )

    print("=" * 50)
    print(text[:5000])
    print("=" * 50)

else:

    print("Judgment div not found")