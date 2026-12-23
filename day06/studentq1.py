#Create a dictionary containing a student's name, age, roll number, and marks.
#Display all the details.
#Update the student's marks.#Add a new key called grade.

student = {
    "name": "Kalpesh",
    "age" : 20,
    "roll number" : 101261,
    "marks" : 80
}

print("Student Details:")
print(student)

#Update marks
student["marks"]=85

#Add new key
student["grade"]= "A"

print("\nUpdated Student Details:")
print(student)