import pandas as pd


def create_features(monthly_data):

    # Create a copy
    data = monthly_data.copy()

    # Extract year and month
    data['Year'] = data['Date'].dt.year
    data['Month'] = data['Date'].dt.month

    # Create time sequence
    data['Time'] = range(1, len(data) + 1)

    # Convert Month into dummy variables
    features = pd.get_dummies(
        data[['Time', 'Month']],
        columns=['Month'],
        drop_first=True,
        dtype=int
    )

    print("Feature engineering completed!")

    return features