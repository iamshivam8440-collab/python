# Use and ,or and not in a simple example.
num=int(input("Enter a number:"))
if num%3==0 and num%5==0:
    print(f"{num} is divisible by 3 and 5:")
elif num%3==0 or num%5==0:
    print(f"{num} is divisible by 3 or 5:")
elif not(num%3==0 or num%5==0):
    print(f"{num} is not divisible by 3 and 5:")