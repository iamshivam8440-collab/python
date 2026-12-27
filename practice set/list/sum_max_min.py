# Find the sum of Maximum and minimum number of list.
number=[21,23,54,56,43]

'''For maximum number'''

max=number[0]
for i in range(0,5):
    if(max<number[i]):
        max=number[i]
print("Max number is:",max)    

'''For minimum number'''

min=number[0]
for i in range(0,5):
    if(min>number[i]):
        min=number[i]
print("Minimum number is:",min)        

'''Sum of maximum and minimum number'''

sum=max+min
print("Sum is:",sum)