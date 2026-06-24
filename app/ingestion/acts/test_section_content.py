

import requests

from bs4 import BeautifulSoup

url = (
    "https://www.advocatekhoj.com/library/bareacts/"
    "advocate/1.php?Title=Advocates Act, 1961"
    "&STitle=Short title, extend and commencement"
)

html = requests.get(
    url,
    timeout=30
).text

print("HTML Length:", len(html))

print("\nFIRST 3000 CHARS:\n")

print(html[:3000])