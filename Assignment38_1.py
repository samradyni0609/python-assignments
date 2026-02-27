import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

print("First 5 Records:\n", df.head())
print("\nLast 5 Records:\n", df.tail())
print("\nRows and Columns:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)