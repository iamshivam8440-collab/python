# Check wheather three side lengths can form a triangle.If so, classify it by side lengths.
side1=int(input("Enter first side: "))
side2=int(input("Enter second side: "))
side3=int(input("Enter third side: "))
if((side1+side2)>side3 or (side1+side3)>side2 or (side2+side2)>side1):
    if(side1==side2 and side3==side2):
        print("Equiletral triangle: ")
    elif((side1==side2) or (side2==side3) or (side3==side1)):
        print("Isosceles triangle: ")
    else:
        print("Scalene triagle: ")
else:
    print("Triangle not form: ")