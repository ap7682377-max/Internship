#Q11. Write a function that takes a number n and returns the sum of numbers from 1 to n.

def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i 
        return total

print("Sum =", sum_n(5))