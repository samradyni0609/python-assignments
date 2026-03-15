import pandas as pd
from sklearn.linear_model import LinearRegression

# Step 1: Load dataset
data = pd.read_csv("study_performance.csv")

# Step 2: Prepare data
X = data[['StudyHours']]
y = data['Marks']

# Step 3: Train model
model = LinearRegression()
model.fit(X, y)

# Step 4: Print coefficient and intercept
print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)