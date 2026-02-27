infile = open("animals.txt","r")
count=0
for line in infile:
    count+=1
print("The number of lines is:",count)
infile.close()s