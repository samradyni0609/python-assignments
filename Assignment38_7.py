import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

colors = df["FinalResult"].map({0: "red", 1: "green"})

plt.scatter(df["StudyHours"], df["PreviousScore"], c=colors)
plt.xlabel("Study Hours")
plt.ylabel("Previous Score")
plt.title("StudyHours vs PreviousScore")
plt.show()