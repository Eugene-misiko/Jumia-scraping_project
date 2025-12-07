# Things to scrape
#link tags
# i) Product Name
# ii) Brand Name
# iii) Price (Ksh)
# iv) Discount if Available (%)
# v) Total Number of Reviews
# vi) Product Rating (out of 5).              
from bs4 import BeautifulSoup
import requests
import csv

url = "https://www.jumia.co.ke/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Each product card
products = soup.find_all("article", class_="prd")
print(soup)
with open("Jumia.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Product Name", 
        "Brand Name",
        "Price (Ksh)", 
        "Discount (%)", 
        "Rating (out of 5)", 
        "Total Reviews",
        "Product Link"
    ])

    for product in products:

        # Product name
        name_tag = product.find("h3", class_="name")
        name = name_tag.text.strip() if name_tag else "N/A"

        # Brand name
        brand_tag = product.find("div", class_="brand")
        brand = brand_tag.text.strip() if brand_tag else "N/A"

        # Price
        price_tag = product.find("div", class_="prc")
        price = price_tag.text.strip() if price_tag else "N/A"

        # Discount
        discount_tag = product.find("div", class_="bdg_dsct")
        discount = discount_tag.text.strip() if discount_tag else "0%"

        # Rating
        rating_tag = product.find("div", class_="stars _s")
        rating = rating_tag["data-rating"] if rating_tag else "N/A"

        # Total reviews
        review_tag = product.find("div", class_="rev")
        reviews = review_tag.text.strip() if review_tag else "0"

        # Product link
        link_tag = product.find("a", class_="core")
        link = "https://www.jumia.co.ke" + link_tag["href"] if link_tag else "N/A"
       
        writer.writerow([name, brand, price, discount, rating, reviews, link])

print("Data scraped successfully!")

    
