import pandas as pd
import matplotlib.pyplot as plt
from data_loader import load_data

def create_visualizations(df):
    # City-wise Sales Bar Chart
    city_sales = df.groupby("city")["price"].sum().sort_values()

    plt.figure()
    city_sales.plot(kind="bar")
    plt.title("City-wise Sales")
    plt.xlabel("City")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("output/city_wise_sales.png")
    plt.close()

    # Category-wise Sales Pie Chart
    category_sales = df.groupby("product_category")["price"].sum()

    plt.figure()
    category_sales.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category-wise Sales Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("output/category_sales.png")
    plt.close()


if __name__ == "__main__":
    df = load_data("output/cleaned_data.csv")
    create_visualizations(df)
    print("✅ Visualizations saved in output folder")
