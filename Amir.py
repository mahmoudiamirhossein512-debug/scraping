import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://example-shop.com/products"


headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)


if response.status_code == 200:
    print("connection successful")

    soup = BeautifulSoup(response.text, "html.parser")

    data = [{"product_name": "Test", "price": "1000"}]

    df = pd.DataFrame(data)
    print(df)

    soup = BeautifulSoup(response.text, "html.parser")


products = soup.find_all("div", class_="product-card")

data = []

for item in products:
    name = item.find("h2", class_="product-title").text.strip()
    price = item.find("span", class_="price").text.strip()

    data.append({"product_name": name, "price": price})


df = pd.DataFrame(data)


df.to_excel("products_list.xlsx", index=False)


df = pd.DataFrame(data)


df.to_excel("products_list.xlsx", index=False)

print("Excel file created successfully!")
