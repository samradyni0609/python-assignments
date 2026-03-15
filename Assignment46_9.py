import pandas as pd
from sklearn.linear_model import LinearRegression

# Step 1: Load dataset
data = pd.read_csv("student_performance.csv")

# Step 2: Features and target
X = data[['StudyHours', 'SleepHours']]
y = data['Marks']

# Step 3: Train model
model = LinearRegression()
model.fit(X, y)

# Step 4: Print coefficients and intercept
print("Coefficient for StudyHours:", model.coef_[0])
print("Coefficient for SleepHours:", model.coef_[1])
print("Intercept:", model.intercept_)