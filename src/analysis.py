import pandas as pd
from data_loader import load_data

def sales_analysis(df):
    insights = []

    # 1. Total Sales
    total_sales = df["price"].sum()
    insights.append(f"Total Sales: ₹{total_sales:,.2f}")

    # 2. Order Status Count
    status_count = df["order_status"].value_counts()
    insights.append("\nOrder Status Breakdown:")
    insights.append(status_count.to_string())

    # 3. City-wise Sales
    city_sales = df.groupby("city")["price"].sum().sort_values(ascending=False)
    insights.append("\nCity-wise Sales:")
    insights.append(city_sales.to_string())

    # 4. Category-wise Sales
    category_sales = df.groupby("product_category")["price"].sum()
    insights.append("\nCategory-wise Sales:")
    insights.append(category_sales.to_string())

    return insights


if __name__ == "__main__":
    df = load_data("output/cleaned_data.csv")
    insights = sales_analysis(df)

with open("output/insights.txt", "w", encoding="utf-8") as f:
        for line in insights:
            f.write(str(line) + "\n")

print("✅ Sales analysis completed. Insights saved to output/insights.txt")
