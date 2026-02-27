import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("student_performance_ml.csv")

X = df.drop("FinalResult", axis=1)
y = df["FinalResult"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train,y_train)

new_students = pd.DataFrame([
    [5,80,60,6,7],
    [2,50,40,3,6],
    [7,90,70,8,8],
    [4,60,55,5,6],
    [6,85,65,7,7]
], columns=X.columns)

pred = model.predict(new_students)

for i,p in enumerate(pred,1):
    print("Student",i,"-> PASS" if p==1 else "FAIL")