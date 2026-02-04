filename=input("Enter file name:")

String=input("Enter string to search:")

with open(filename,"r") as file:
    data= file.read()

count = data.count(String)

print("Frequency:",count)
