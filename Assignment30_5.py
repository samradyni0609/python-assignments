filename =input("Enter file name:")
word = input("Enter word to search:")


found = False


with open(filename,"r") as file:
    for line in file:
        if word in line:
            found = True



if found:
    print("Word",word,"is found in",filename)
else:
    print("Word",word,"is not found in",filename)
