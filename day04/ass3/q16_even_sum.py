#Q16. Write a function that takes a list of numbers and returns the sum of all even numbers.

def even_sum(numbers):
    total = 0

    for num in numbers:
        if num % 2 == 0:
            total = total + num 

    return total

print("Even Sum =", even_sum([1, 2, 3, 4, 5, 6]))