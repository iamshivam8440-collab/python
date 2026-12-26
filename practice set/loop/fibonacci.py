# Print the fibonacci series for N terms.
num=(input("Enter a number: "))
first=0
second=1
next=0
print("Fibonacci series:",first,end=" ")
for i in range(2,num+1):
    first=second
    second=next
    next=first+second
    print(next,end=" ")
