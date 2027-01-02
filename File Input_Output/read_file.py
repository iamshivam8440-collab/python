# # Read text file 
# f=open("read.txt")
# data=f.read()
# print(data)
# f.close()   
with open("read.txt", "r") as f:
    data = f.read()
    print(data)