import requests
from bs4 import BeautifulSoup

url = (
    "https://www.advocatekhoj.com/library/bareacts/"
    "advocate/1.php?Title=Advocates Act, 1961"
    "&STitle=Short title, extend and commencement"
)

html = requests.get(url).text

soup = BeautifulSoup(html, "html.parser")

text = soup.get_text("\n", strip=True)

lines = [
    line.strip()
    for line in text.split("\n")
    if line.strip()
]

for i, line in enumerate(lines[:30]):
    print(i, "=>", line)