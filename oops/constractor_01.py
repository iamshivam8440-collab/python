# Create constractor in the class.
class student:
    college="United Institude Of Management"
    college_code="01210"
    course="BCA"
    def __init__(self,fullname,roll,address):
        self.name=fullname
        self.Roll=roll
        self.add=address
    def show(self):
        print("<-----Student Details----->")
        print(f"Name:{name}")
        print(f"Roll:{roll}")
        print(f"Course:{student.course}")
        print(f"College code:{student.college_code}")
        print(f"College:{student.college}")
        print(f"Address:{address}")

name=input("Enter student name:")
roll=input("Enter student roll no:")
address=input("Enter student address:")
s1=student(name,roll,address) # Parameterized Constractor call
s1.show()