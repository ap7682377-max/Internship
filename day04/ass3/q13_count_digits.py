#Q13. Write a function that takes a number and returns the count of digits in the number.

def count_digits(num):
    num = abs(num)
    count = 0

    if num == 0:
        return 1

    while num > 0:
        count = count + 1
        num = num // 10

        return count

print("Number of Digits =", count_digits(12345))
