import requests
from bs4 import BeautifulSoup
import pandas as pd

all_products = []

for page in range(1, 51):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    print(f"Scraping Page {page}")

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Could not access page {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("article", class_="product_pod")

    for product in products:

        name = product.h3.a["title"]

        price = product.find("p", class_="price_color").text

        rating = product.find("p")["class"][1]

        all_products.append({
            "Product Name": name,
            "Price": price,
            "Rating": rating
        })

df = pd.DataFrame(all_products)

df.to_csv("products.csv", index=False)

print("\nScraping completed!")
print(f"Total Products: {len(df)}")