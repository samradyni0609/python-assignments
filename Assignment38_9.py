import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

plt.scatter(df["AssignmentsCompleted"], df["FinalResult"])
plt.xlabel("Assignments Completed")
plt.ylabel("Final Result")
plt.title("Assignments vs Final Result")
plt.show()