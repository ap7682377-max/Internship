#Q12. Write a function that takes a number and returns its factorial.

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
        return fact

print("Factorial =", factorial(5))