
#Q5. Write a function that takes three numbers and returns the largest number.

def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print("Largest Number =", largest(10, 25, 15))