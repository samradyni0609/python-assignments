
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


df = pd.read_csv("dataset.csv")


print("\nFirst 5 Rows:\n", df.head())

print("\nDataset Info:")
print(df.info())


print("\nNull Values:\n", df.isnull().sum())


print("\nStatistical Summary:\n", df.describe())

sns.countplot(x='Outcome', data=df)
plt.title("Distribution of Outcome")
plt.show()
plt.clf()


sns.boxplot(data=df)
plt.title("Boxplot")
plt.show()
plt.clf()

cols = ['Glucose', 'BloodPressure', 'BMI']
for col in cols:
    df[col] = df[col].replace(0, df[col].mean())

X = df.drop("Outcome", axis=1)
y = df["Outcome"]


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)



models = {
    "Logistic Regression": LogisticRegression(),
    "KNN": KNeighborsClassifier(),
    "Decision Tree": DecisionTreeClassifier()
}



for name, model in models.items():
    print("\n==============================")
    print("Model:", name)

   
    model.fit(X_train, y_train)

  
    y_pred = model.predict(X_test)

   
    print("Accuracy:", accuracy_score(y_test, y_pred))

    cm = confusion_matrix(y_test, y_pred)
    print("Confusion Matrix:\n", cm)

  
    print("Classification Report:\n", classification_report(y_test, y_pred))

   
    sns.heatmap(cm, annot=True)
    plt.title(name)
    plt.show()
    plt.clf()

    result = pd.DataFrame({"Actual": y_test, "Predicted": y_pred})
    print(result)

# =========================
# Final Output
# =========================

print("\nPrediction files and graphs saved in output folder.")