import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("study_performance.csv")

# Prepare data
X = data[['StudyHours']]
y = data['Marks']

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict marks for 6 hours study
predicted_marks = model.predict([[6]])

print("Predicted Marks for 6 Study Hours:", predicted_marks[0])