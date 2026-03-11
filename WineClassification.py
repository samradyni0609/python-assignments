
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


# -----------------------------
# Step 1 : Get Data
# -----------------------------
print("STEP 1 : Loading Dataset")

data = pd.read_csv("wine_dataset.csv")

print("\nDataset Preview:")
print(data.head())


# -----------------------------
# Step 2 : Clean, Prepare and Manipulate Data
# -----------------------------
print("\nSTEP 2 : Data Preparation")

# Features
X = data.drop("Class", axis=1)

# Target
y = data["Class"]

print("Features Shape :", X.shape)
print("Target Shape :", y.shape)


# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Data :", X_train.shape)
print("Testing Data :", X_test.shape)


# -----------------------------
# Step 3 : Train Model
# -----------------------------
print("\nSTEP 3 : Training Model")

model = DecisionTreeClassifier()

model.fit(X_train, y_train)

print("Model Training Completed")


# -----------------------------
# Step 4 : Test Data
# -----------------------------
print("\nSTEP 4 : Testing Model")

predictions = model.predict(X_test)

print("Predicted Values:")
print(predictions)


# -----------------------------
# Step 5 : Calculate Accuracy
# -----------------------------
print("\nSTEP 5 : Calculating Accuracy")

accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy :", accuracy)