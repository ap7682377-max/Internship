#Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company:
    def __init__(self, employees):
        self.employees = employees

    def display(self):
        for emp in self.employees:
            print("Name:", emp.name)
            print("Salary:", emp.salary)

e1 = Employee("Samruddhi", 25000)
e2 = Employee("Kalpesh", 30000)
e3 = Employee("Pratiksha", 30000)

c1 = Company([e1, e2, e3])

c1.display()
       
        