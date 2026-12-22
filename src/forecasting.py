import pandas as pd


def forecast_future(model, features, months=12):

    # Generate future dates
    future_dates = pd.date_range(
        start='2018-01-01',
        periods=months,
        freq='MS'
    )

    # Create future features
    future_data = pd.DataFrame({
        'Time': range(
            len(features) + 1,
            len(features) + months + 1
        ),
        'Month': future_dates.month
    })

    # Convert month into dummy variables
    future_features = pd.get_dummies(
        future_data,
        columns=['Month'],
        drop_first=True,
        dtype=int
    )

    # Match training feature columns
    future_features = future_features.reindex(
        columns=features.columns,
        fill_value=0
    )

    # Predict future sales
    future_sales = model.predict(future_features)

    # Store forecast results
    forecast = pd.DataFrame({
        'Date': future_dates,
        'Predicted Sales': future_sales
    })

    print("Future sales forecasting completed!")

    return forecast