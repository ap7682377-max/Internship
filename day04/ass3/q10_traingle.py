#Q10. Write a function that takes three sides of a triangle and returns whether the triangle is valid.

def traingle(a, b, c):
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        return "Valid Traingle"
    else:
        return "Invalid Traingle"


print(traingle(3, 4, 5))