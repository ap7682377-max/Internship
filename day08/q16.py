#Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.

class Student:
    def __init__(self, name):
        self.name = name

class Classroom:
    def __init__(self, students):
        self.students = students

    def display(self):
        for student in self.students:
            print(student.name)

s1 = Student("Kalpesh")
s2 = Student("Pratiksha")
s3 = Student("Suresh")

c1 = Classroom([s1, s2, s3])

print("Students in Classroom:")
c1.display()
        