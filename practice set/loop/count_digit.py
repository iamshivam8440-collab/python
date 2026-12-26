# Count the digit in a positive integer.
num=int(input("Enter a number: "))
count=0
while(num!=0):
    a=num%10
    count+=1
    num=num//10

print("Number of digit is:",count)