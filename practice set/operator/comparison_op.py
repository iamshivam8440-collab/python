# Demonstrate the comparison operator with simple example.
'''
age=int(input("Enter your age:"))
if age>=18:
    print("Eligible for vote!")
else:
    print("Not eligible for vote!")
'''
marks=int(input("Enter your percentage:"))
if marks>=90:
    grade="A"
elif marks>=80:
    grade="B"
elif marks>=70:
    grade="C"
elif marks>=60:
    grade="D"
else:
    grade="F"
print("Grade ",grade)