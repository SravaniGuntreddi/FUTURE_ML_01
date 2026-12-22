# Sales & Demand Forecasting for Businesses

## Project Overview
This project uses Machine Learning to analyze historical business sales data and predict future monthly sales.

The system helps businesses understand sales patterns and make better decisions about inventory management, demand planning, and business strategies.

## Objectives
- Analyze historical sales data.
- Clean and preprocess the dataset.
- Perform time-based feature engineering.
- Train a Machine Learning model.
- Evaluate model performance.
- Forecast future monthly sales.
- Visualize historical and predicted sales.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## Dataset
Dataset: Sample Superstore Dataset

- Original records: 9,994
- Historical period: 2014–2017
- Monthly records after aggregation: 48
- Target variable: Sales

## Machine Learning Approach

**Algorithm:** Linear Regression

The project uses:
- Time feature
- Monthly dummy variables
- Chronological train-test splitting

Training data: 38 months  
Testing data: 10 months

## Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 10,797.08 |
| MSE | 207,956,925.49 |
| RMSE | 14,420.71 |
| R² Score | 63.37% |

## Future Forecasting

The trained model predicts monthly sales for the next 12 months based on historical sales patterns.

## Project Structure

```text
Sales_Demand_Forecasting/
│
├── data/
│   └── Sample - Superstore.csv
│
├── notebooks/
│   └── eda.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   ├── evaluation.py
│   ├── forecasting.py
│   └── visualization.py
│
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

4. Open the application in your browser.

## Expected Output

- Historical sales data
- Actual vs predicted sales visualization
- Model evaluation metrics
- Future monthly sales forecast
- Interactive Streamlit dashboard

## Conclusion

This project demonstrates how Machine Learning can be used to analyze historical sales data and forecast future sales. The predictions can support business planning and inventory-related decisions.