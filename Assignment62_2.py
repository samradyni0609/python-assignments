
feature_map = [
    [3, 3, 3],
    [0, 0, 0],
    [-3, -3, -3]
]

print("Original Feature Map:")
for row in feature_map:
    print(row)


relu_output = []

for row in feature_map:
    relu_row = []
    for val in row:
        if val < 0:
            relu_row.append(0)
        else:
            relu_row.append(val)
    relu_output.append(relu_row)

print("\nAfter ReLU:")
for row in relu_output:
    print(row)


pooled_output = []


for i in range(0, len(relu_output) - 1, 2):
    row = []
    for j in range(0, len(relu_output[0]) - 1, 2):
        
        region = [
            relu_output[i][j],
            relu_output[i][j+1],
            relu_output[i+1][j],
            relu_output[i+1][j+1]
        ]
        
        max_val = max(region)
        row.append(max_val)
    
    pooled_output.append(row)

print("\nAfter 2x2 Max Pooling:")
for row in pooled_output:
    print(row)