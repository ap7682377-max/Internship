#Unique Student Attendance
#Create two sets representing students attending classes on Monday and Tuesday.
#Find students who attended both days.
#Find students who attended only Monday.
#Find students who attended only Tuesday.


# Unique Student Attendance

# Create two sets
monday = {"Rahul", "Amit", "Priya", "Rohan"}
tuesday = {"Rahul", "Amit", "Priya", "Sneha"}

# Students attending both days
both = monday & tuesday

# Students attending only Monday
only_monday = monday - tuesday

# Students attending only Tuesday
only_tuesday = tuesday - monday

# Display results
print("Students attended both days:", both)
print("Students only attended on Monday:", only_monday)
print("Students only attended on Tuesday:", only_tuesday)
