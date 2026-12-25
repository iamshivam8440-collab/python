# Build a calculator of addition, subtraction, multiplication and division.
num1=int(input("Enter first nuumber: "))
num2=int(input("Enter second number: "))
def sum(num1,num2):
    return num1+num2

def sub(num1,num2):
    return num1-num2

def mul(num1,num2):
    return num1*num2

def div(num1,num2):
    if(num2==0):
        return -1;
    else:
        return num1/num2
    
while True:    
    print("<---------------------------->")
    print("Press 1 for addition:")
    print("Press 2 for subtraction:")
    print("Press 3 for multiplication:")
    print("Press 4 for division")
    print("<---------------------------->")

    choice=int(input("Enter your choice: "))
    if(choice==1):
        print(f"Addition is :{sum(num1,num2)}")
    elif(choice==2):
        print(f"Subtraction is :{sub(num1,num2)}")
    elif(choice==3):
        print(f"Multiplication is :{mul(num1,num2)}")
    elif(choice==4):
        print(f"Division is :{div(num1,num2)}")
    elif(choice==5):
        print("Exit :")
        exit(0)
    else:
        print("Invalid input!")