# Sort a list in ascending and descending order.
l1=[30,24,39,6,13]

'''Sort list in ascending order'''
l1.sort()
print("Sorted list is:",l1)

'''Sort list in descending order'''
print("Sorted list is: [",end="")
for i in range(4,-1,-1):
    print( l1[i],end=", ")
print("]")