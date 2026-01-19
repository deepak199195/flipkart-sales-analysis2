
import pandas as pd

def load_data(file_path):
    """
    Load CSV data into pandas DataFrame
    """
    try:
        df = pd.read_csv(file_path)
        print("✅ Data loaded successfully")
        return df
    except Exception as e:
        print("❌ Error loading data:", e)
        return None


if __name__ == "__main__":
    df = load_data("data/flipkart_sales.csv")
    print(df.head())
    print("\nRows:", df.shape[0], "Columns:", df.shape[1])
