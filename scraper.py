
import requests
from bs4 import BeautifulSoup
import pandas as pd
import random

class Scraper:

    base_url = "https://books.toscrape.com/catalogue/page-{}.html"

    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0"
        }

        self.product_data = []

    def scrape_books(self):

        page = 1
        product_id = 1

        while True:

            url = self.base_url.format(page)

            response = requests.get(
                url,
                headers=self.headers
            )

            if response.status_code != 200:
                break

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            products = soup.select("article.product_pod")

            if len(products) == 0:
                break

            for product in products:

                product_name = product.h3.a["title"]

                price = product.select_one(
                    "p.price_color"
                ).text.strip()

                rating = product.select_one(
                    "p.star-rating"
                )["class"][1]

                availability = product.select_one(
                    "p.instock.availability"
                ).text.strip()

                category = random.choice([
                    "Fiction",
                    "Science",
                    "History",
                    "Technology",
                    "Romance"
                ])

                discount = random.randint(5, 30)

                reviews = random.randint(10, 500)

                self.product_data.append({

                    "ProductID": f"P{product_id}",
                    "ProductName": product_name,
                    "Category": category,
                    "Price": price,
                    "Discount": discount,
                    "Rating": rating,
                    "NumberOfReviews": reviews,
                    "Availability": availability
                })

                product_id += 1

            page += 1

    def get_dataframe(self):
        return pd.DataFrame(self.product_data)
