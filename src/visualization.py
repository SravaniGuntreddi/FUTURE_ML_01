import matplotlib.pyplot as plt


def plot_actual_vs_predicted(y_test, predictions):

    plt.figure(figsize=(10, 5))

    plt.plot(
        range(len(y_test)),
        y_test,
        marker='o',
        label='Actual Sales'
    )

    plt.plot(
        range(len(predictions)),
        predictions,
        marker='o',
        label='Predicted Sales'
    )

    plt.title("Actual vs Predicted Sales")
    plt.xlabel("Test Months")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid(True)

    plt.show()


def plot_future_forecast(monthly_data, forecast):

    plt.figure(figsize=(12, 5))

    plt.plot(
        monthly_data['Date'],
        monthly_data['Sales'],
        label='Historical Sales'
    )

    plt.plot(
        forecast['Date'],
        forecast['Predicted Sales'],
        marker='o',
        label='Forecasted Sales'
    )

    plt.title("Sales Forecasting")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid(True)

    plt.show()