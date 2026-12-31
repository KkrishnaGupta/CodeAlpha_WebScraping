# Task 1: Web Scraping (practice website: books.toscrape.com)
import requests
import pandas as pd
from bs4 import BeautifulSoup

books = []

for page in range(1, 51):  # 50 pages
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url, timeout=20)
    response.raise_for_status()  # stop if the page did not load
    soup = BeautifulSoup(response.content, "html.parser")

    for item in soup.select("article.product_pod"):
        books.append({
            "title": item.h3.a["title"],
            "price": float(item.select_one(".price_color").text.replace("£", "")),
            "rating": item.select_one("p.star-rating")["class"][1],
            "availability": item.select_one(".availability").text.strip(),
        })
    print("Page done:", page)

pd.DataFrame(books).to_csv("books.csv", index=False)
print("Saved", len(books), "books to books.csv")