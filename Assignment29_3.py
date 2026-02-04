import sys

SourceFile=sys.argv[1]


with open(SourceFile,"r") as source:
    data = source.read()

with open("Demo.txt","w") as destination:
    destination.write(data)

print("File copied successfully")
