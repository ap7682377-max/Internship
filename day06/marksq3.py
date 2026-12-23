#Student Marks Management System
#Store student names and their marks in a dictionary.
#Add new students.
#Search for a student.
#Update marks.
#Delete a student.
#Display the topper.

students = {
    "Raj ": 80,
    "Pratiksha": 90,
    "Kalpesh": 90
}

#Add new student
students["Amit"] = 85

print("Student Records:")
print(students)

#search student
name = input("\nEnter student name to search:")

if name in students:
    print("Marks:", students[name])
else:
    print("Student not found")

#Update marks
def update_marks() :
    name = input("\nEnter student name to update marks: ")
if name in students:
    marks = int(input("Enter new marks:"))
    students[name]= marks
    print("Marks Updated Successfully")

#Delete student
def delete_student():
    name = input("\n  Enter student name to delete:")

if name in students:
    del students[name]
    print("Student deleted")
else:
    print("Student not found")

#Display topper
topper = max(students, key = students.get)

print("\nTopper:", topper)
print("Marks:", students[topper])



