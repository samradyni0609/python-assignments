
x = 2
w = 0.5
bias = 0.1
target = 1
learning_rate = 0.01

y_pred = (x * w) + bias

error = target - y_pred

w_new = w + (learning_rate * error * x)


print("Old Weight:", w)
print("Prediction:", y_pred)
print("Error:", error)
print("Updated Weight:", w_new)