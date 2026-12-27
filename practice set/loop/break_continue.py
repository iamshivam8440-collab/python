# Impliment break and continue in a simple example.
print("<-----Break----->")
for i in range(1,20):
    print(i,end=" ")  
    if(i==10):
        break
print("\n<-----Continue----->")
for i in range(1,20):
    if(i==10):
        continue
    print(i,end=" ")