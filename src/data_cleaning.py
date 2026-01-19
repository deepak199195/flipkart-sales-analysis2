import pandas as pd
from data_loader import load_data

def clean_data(df):
    """
    Perform basic data cleaning
    """
    # remove duplicates
    df = df.drop_duplicates()

    # handle missing values
    df = df.dropna()

    # convert date column
    df["order_date"] = pd.to_datetime(df["order_date"])

    return df


if __name__ == "__main__":
    df = load_data("data/flipkart_sales.csv")
    clean_df = clean_data(df)

    clean_df.to_csv("output/cleaned_data.csv", index=False)

    print("✅ Data cleaned and saved to output/cleaned_data.csv")
    print("Final rows:", clean_df.shape[0])
