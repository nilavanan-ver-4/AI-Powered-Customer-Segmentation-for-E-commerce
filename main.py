import pandas as pd

def show_dataset():
    # Change 'your_dataset.csv' to your actual file name
    data_path = 'data/online_retail_II.csv'
    df = pd.read_csv(data_path)
    print("First 5 rows of the dataset:")
    print(df.head())

if __name__ == "__main__":
    show_dataset()