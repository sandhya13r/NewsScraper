import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

headlines = []
for tag in soup.find_all(['h2', 'h3']):
    text = tag.get_text(strip=True)
    if text and len(text.split()) > 2:
        headlines.append(text)

with open("headlines.txt", "w", encoding="utf-8") as file:
    for line in headlines:
        file.write(line + "\n")

print("Headlines scraped and saved to 'headlines.txt'")

