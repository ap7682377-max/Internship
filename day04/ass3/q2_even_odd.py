#Q2. Write a function that takes a number as input and returns whether the number is even or
#odd.

def even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

result = even_odd(7)
print("Number is:", result)