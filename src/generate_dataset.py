
import pandas as pd
import random
from datetime import datetime, timedelta

# number of rows
rows = 1000

categories = ["Electronics", "Fashion", "Grocery", "Home", "Books"]
products = {
    "Electronics": ["Mobile", "Laptop", "Headphones", "Smart TV"],
    "Fashion": ["T-Shirt", "Jeans", "Shoes", "Jacket"],
    "Grocery": ["Rice", "Oil", "Sugar", "Snacks"],
    "Home": ["Bed Sheet", "Curtains", "Cookware"],
    "Books": ["Novel", "Comics", "Notebook"]
}
cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune", "Kolkata"]
status = ["Delivered", "Cancelled", "Returned"]

data = []

start_date = datetime(2024, 1, 1)

for i in range(1, rows + 1):
    category = random.choice(categories)
    product = random.choice(products[category])
    record = [
        f"ORD{i:05d}",
        (start_date + timedelta(days=random.randint(0, 365))).date(),
        category,
        product,
        random.choice(cities),
        random.randint(200, 80000),
        random.choice(status)
    ]
    data.append(record)

df = pd.DataFrame(data, columns=[
    "order_id",
    "order_date",
    "product_category",
    "product_name",
    "city",
    "price",
    "order_status"
])

df.to_csv("data/flipkart_sales.csv", index=False)

print("✅ flipkart_sales.csv generated successfully with 1000 rows")
