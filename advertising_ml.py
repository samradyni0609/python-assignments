import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 1: Get Data
df = pd.read_csv("MarvellousAdvertising.csv")
print("Dataset:")
print(df)

# Step 2: Prepare Data
X = df[['TV','radio','newspaper']]
y = df['sales']

# Step 3: Train Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=0)

model = LinearRegression()
model.fit(X_train, y_train)

# Step 4: Test Data
y_pred = model.predict(X_test)

# Step 5: Display Results
result = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred})

print("Actual vs Predicted Values")
print(result)