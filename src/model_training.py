from sklearn.linear_model import LinearRegression


def train_model(X_train, y_train):

    # Create Linear Regression model
    model = LinearRegression()

    # Train the model
    model.fit(X_train, y_train)

    print("Model trained successfully!")

    return model


def predict_sales(model, X_test):

    # Predict sales
    predictions = model.predict(X_test)

    return predictions