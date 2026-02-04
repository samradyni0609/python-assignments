SourceFile =input("Enter source file name:")
DestinationFile =input("Enter destination file name:")


with open(SourceFile,"r") as source:
    data = source.read()

with open(DestinationFile,"w") as destination:
    destination.write(data)
    
    

print("File copied successfully")
