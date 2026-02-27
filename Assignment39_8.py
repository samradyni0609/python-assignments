# ==========================================
# Student Performance Prediction - Full ML Program
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

# 1. Load dataset
df = pd.read_csv("student_performance_ml.csv")
print("Dataset Loaded Successfully\n")

# 2. Basic Data Analysis
print("First 5 rows:\n", df.head())
print("\nDataset Summary:\n", df.describe())

# 3. Visualization (example histogram)
plt.hist(df["StudyHours"])
plt.title("Distribution of Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.show()

# 4. Prepare features and target
X = df.drop("FinalResult", axis=1)
y = df["FinalResult"]

# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
print("\nModel trained successfully.")

# 7. Predict on test data
y_pred = model.predict(X_test)

# 8. Accuracy calculation
acc = accuracy_score(y_test, y_pred) * 100
print(f"\nModel Accuracy: {acc:.2f}%")

# 9. Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
ConfusionMatrixDisplay(cm).plot()
plt.show()

# 10. Predict new student
new_student = pd.DataFrame(
    [[6, 85, 66, 7, 7]],
    columns=X.columns
)

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("\nNew Student Prediction: PASS")
else:
    print("\nNew Student Prediction: FAIL")

# 11. Final Conclusion
print("\nConclusion:")
print("Study hours, attendance, and previous scores strongly influence student success.")
print("Decision Tree model can effectively predict pass/fail outcomes.")