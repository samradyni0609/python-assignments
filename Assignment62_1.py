
image = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

kernel = [
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
]


feature_map = []


for i in range(3):  
    row = []
    for j in range(3): 
        
        print(f"\nRegion ({i},{j}):")
        
        result = 0
        
        
        for ki in range(3):
            for kj in range(3):
                val = image[i + ki][j + kj]
                k = kernel[ki][kj]
                
                print(f"{val}*{k}", end="  ")
                
                result += val * k
        
        print("\nOutput =", result)
        row.append(result)
    
    feature_map.append(row)


print("\nFinal Feature Map:")
for row in feature_map:
    print(row)