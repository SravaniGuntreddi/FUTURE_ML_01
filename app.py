import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.preprocessing import load_data, preprocess_data
from src.feature_engineering import create_features
from src.model_training import train_model, predict_sales
from src.evaluation import evaluate_model
from src.forecasting import forecast_future


# Page configuration
st.set_page_config(
    page_title="Sales Forecasting System",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Sales & Demand Forecasting System")

st.write(
    "Predict future business sales using Machine Learning."
)


# Load dataset
df = load_data()

# Preprocess data
monthly_data = preprocess_data(df)

# Display historical data
st.subheader("Historical Sales Data")
st.dataframe(monthly_data)


# Feature engineering
features = create_features(monthly_data)

# Train-test split
train_size = int(len(monthly_data) * 0.8)

X_train = features.iloc[:train_size]
X_test = features.iloc[train_size:]

y_train = monthly_data['Sales'].iloc[:train_size]
y_test = monthly_data['Sales'].iloc[train_size:]


# Train model
model = train_model(X_train, y_train)

# Predictions
predictions = predict_sales(model, X_test)


# Model evaluation
st.subheader("Model Evaluation")

mae, mse, rmse, r2 = evaluate_model(
    y_test, predictions
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("MAE", f"{mae:.2f}")
col2.metric("MSE", f"{mse:.2f}")
col3.metric("RMSE", f"{rmse:.2f}")
col4.metric("R² Score", f"{r2:.2%}")


# Actual vs Predicted
st.subheader("Actual vs Predicted Sales")

comparison = pd.DataFrame({
    "Actual Sales": y_test.values,
    "Predicted Sales": predictions
})

st.line_chart(comparison)


# Final model
final_model = train_model(
    features,
    monthly_data['Sales']
)


# Future forecasting
st.subheader("Future Sales Forecast")

forecast = forecast_future(
    final_model,
    features,
    months=12
)

st.dataframe(forecast)

st.line_chart(
    forecast.set_index('Date')['Predicted Sales']
)

st.success("Sales forecasting completed successfully!")