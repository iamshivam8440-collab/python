# Find the sum of all even number from 1 to N.
num=int(input("Enter a number: "))
e_count=0
for i in range(0,num+1):
    if(i%2==0):
        e_count+=i

print("Sum of even number is:",e_count)   