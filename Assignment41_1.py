import math
from Dataset import dataset


x_new = int(input("Enter X coordinate: "))
y_new = int(input("Enter Y coordinate: "))

distances = []


for point in dataset:
    name, x, y, label = point
    distance = math.sqrt((x - x_new)**2 + (y - y_new)**2)
    distances.append((name, distance, label))


distances.sort(key=lambda x: x[1])

k = 3
neighbors = distances[:k]

print("\nNearest Neighbors:")

labels = []

for n in neighbors:
    print(n[0], "- Distance:", round(n[1],2))
    labels.append(n[2])

prediction = max(set(labels), key=labels.count)

print("\nPredicted Class:", prediction)