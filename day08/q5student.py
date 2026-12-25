#Create a class Student with name and marks.
#Add a method to display student details.

class Student:
    def __init__(self, name , marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)

s1 = Student ("Kalpesh", 85)
s1.display()
        