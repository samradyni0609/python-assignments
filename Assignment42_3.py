import matplotlib.pyplot as plt


X = [1, 2, 3, 4, 5]         
Y = [20000, 25000, 30000, 35000, 40000]   

n = len(X)


mean_x = sum(X) / n
mean_y = sum(Y) / n


num = 0
den = 0

for i in range(n):
    num += (X[i] - mean_x) * (Y[i] - mean_y)
    den += (X[i] - mean_x) ** 2

m = num / den


c = mean_y - m * mean_x

print("Slope (m) =", m)
print("Intercept (c) =", c)


x_new = 6
predicted_salary = m * x_new + c

print("\nPredicted Salary for 6 Years Experience: ₹", int(predicted_salary))


y_pred = []

for x in X:
    y_pred.append(m * x + c)


plt.scatter(X, Y, label="Data Points")
plt.plot(X, y_pred, label="Regression Line")

plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.title("Experience vs Salary Regression")

plt.legend()

plt.show()