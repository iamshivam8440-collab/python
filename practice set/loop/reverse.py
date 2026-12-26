# Reverse the digit of an integer.
num=int(input("Enter a number: "))
rem=0
while(num!=0):
    a=num%10
    rem=rem*10+a
    num=num//10

print("Reverse integer is:",rem)