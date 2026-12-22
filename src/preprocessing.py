import pandas as pd
from pathlib import Path


def load_data():

    # Locate the dataset
    file_path = Path(__file__).resolve().parent.parent / "data" / "Sample - Superstore.csv"

    # Load dataset
    df = pd.read_csv(file_path, encoding="latin1")

    print("Dataset loaded successfully!")

    return df


def preprocess_data(df):

    # Convert date columns
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna(subset=['Order Date', 'Sales'])

    # Aggregate sales monthly
    monthly_data = df.groupby(
        df['Order Date'].dt.to_period('M')
    )['Sales'].sum().reset_index()

    monthly_data.columns = ['Date', 'Sales']

    monthly_data['Date'] = monthly_data['Date'].dt.to_timestamp()

    print("Data preprocessing completed!")

    return monthly_data