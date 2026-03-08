
X = [1,2,3,4,5]
Y = [3,4,2,4,5]

n = len(X)


mean_x = sum(X)/n
mean_y = sum(Y)/n


num = 0
den = 0

for i in range(n):
    num += (X[i]-mean_x)*(Y[i]-mean_y)
    den += (X[i]-mean_x)**2

m = num/den


c = mean_y - m*mean_x

print("Regression Equation: Y =",round(m,2),"X +",round(c,2))

print("\nPredicted Y values:")

y_pred = []

for i in range(n):
    pred = m*X[i] + c
    y_pred.append(pred)
    print("X =",X[i],"Actual Y =",Y[i],"Predicted Y =",round(pred,2))


mse = 0

for i in range(n):
    mse += (Y[i]-y_pred[i])**2

mse = mse/n

print("\nMean Squared Error (MSE) =",round(mse,2))


ss_total = 0
ss_res = 0

for i in range(n):
    ss_total += (Y[i]-mean_y)**2
    ss_res += (Y[i]-y_pred[i])**2

r2 = 1 - (ss_res/ss_total)

print("R^2 Score =",round(r2,2))