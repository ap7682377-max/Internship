#Q15. Write a function that takes a number and returns whether it is a palindrome.

def palindrome(num):
    original = num 
    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10

    if original >= 0 and original == rev:
        return "Palindrome"
    else:
        return "Not a Palindrome"


print(palindrome(121))
    