#Q17. Write a function that takes a list and returns the largest element without using max().

def largest(numbers):
    big = numbers[0]

    for num in numbers:
        if num > big:
            big = num

    return big


print("Largest Elemeent =", largest([10, 25, 15, 40, 30]))