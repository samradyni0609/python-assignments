import math
from Dataset import dataset

x_new = 2
y_new = 2

distances = []


for point in dataset:
    name, x, y, label = point
    distance = math.sqrt((x - x_new)**2 + (y - y_new)**2)
    distances.append((name, distance, label))


distances.sort(key=lambda x: x[1])


def predict(k):
    neighbors = distances[:k]
    labels = [n[2] for n in neighbors]
    prediction = max(set(labels), key=labels.count)
    return prediction


print("Prediction Results")

for k in [1,3,5]:
    print("K =", k, "->", predict(k))