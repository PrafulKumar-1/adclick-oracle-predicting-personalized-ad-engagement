import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, roc_curve
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Generate synthetic data
def generate_synthetic_data(n_samples=1000):
    data = {
        'user_id': range(1, n_samples + 1),
        'age': np.random.randint(18, 65, n_samples),
        'gender': np.random.choice(['Male', 'Female'], n_samples),
        'location': np.random.choice(['USA', 'Europe', 'Asia'], n_samples),
        'ad_id': np.random.randint(100, 200, n_samples),
        'ad_topic': np.random.choice(['Technology', 'Fashion', 'Sports', 'Finance'], n_samples),
        'device': np.random.choice(['Mobile', 'Desktop', 'Tablet'], n_samples),
        'timestamp': [datetime.now() - timedelta(days=i) for i in range(n_samples)],
        'clicked': np.random.choice([0, 1], n_samples, p=[0.8, 0.2])  # Simulate 20% CTR
    }
    return pd.DataFrame(data)

# Preprocess the data
def preprocess_data(df):
    # Convert categorical features to numerical using one-hot encoding
    df = pd.get_dummies(df, columns=['gender', 'location', 'ad_topic', 'device'])

    # Convert timestamp to numerical (seconds since epoch)
    df['timestamp'] = df['timestamp'].apply(lambda x: x.timestamp())

    return df

# Train the model
def train_model(df):
    # Split data into features (X) and target (y)
    X = df.drop(['user_id', 'clicked'], axis=1)
    y = df['clicked']

    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train a logistic regression model
    model = LogisticRegression(solver='liblinear', random_state=42)
    model.fit(X_train, y_train)

    return model, X_test, y_test

# Evaluate the model
def evaluate_model(model, X_test, y_test):
    # Make predictions on the test set
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # Calculate accuracy and AUC
    accuracy = accuracy_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)

    print(f"Accuracy: {accuracy}")
    print(f"AUC: {auc}")

    # Plot ROC curve
    fpr, tpr, thresholds = roc_curve(y_test, y_prob)
    plt.plot(fpr, tpr, label=f'AUC = {auc:.2f}')
    plt.plot([0, 1], [0, 1], 'k--')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curve')
    plt.legend()
    plt.show()

# Main function
def main():
    # Generate synthetic data
    df = generate_synthetic_data()

    # Preprocess the data
    df = preprocess_data(df)

    # Train the model
    model, X_test, y_test = train_model(df)

    # Evaluate the model
    evaluate_model(model, X_test, y_test)

if __name__ == "__main__":
    main()