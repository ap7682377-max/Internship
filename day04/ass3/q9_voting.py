#Q9. Write a function that takes age as input and returns whether the person is eligible to vote.

def voting(age):
    if age >=18:
      return "Eligible to Vote"
    else:
       return "Not Eligible to Vote"

print(voting (20))