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

text = judgment_div.get_text(
    separator="\n",
    strip=True
)

with open(
    "36617864.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(text)

print("Saved 36617864.txt")