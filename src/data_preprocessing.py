def load_data(file_path):
    """Load data from a specified file path."""
    import pandas as pd
    data = pd.read_csv(file_path)
    return data

def clean_data(data):
    """Clean the data by handling missing values and duplicates."""
    data = data.dropna()
    data = data.drop_duplicates()
    return data

def transform_data(data):
    """Transform the data for analysis, such as encoding categorical variables."""
    data = pd.get_dummies(data, drop_first=True)
    return data

def preprocess_data(file_path):
    """Main function to load, clean, and transform data."""
    data = load_data(file_path)
    data = clean_data(data)
    data = transform_data(data)
    return data