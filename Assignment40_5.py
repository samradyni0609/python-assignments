import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("student_performance_ml.csv")

X = df.drop("FinalResult", axis=1)
y = df["FinalResult"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train,y_train)

y_pred = model.predict(X_test)

manual_acc = (y_pred == y_test).sum() / len(y_test)
sklearn_acc = accuracy_score(y_test,y_pred)

print("Manual Accuracy:", manual_acc)
print("Sklearn Accuracy:", sklearn_acc)