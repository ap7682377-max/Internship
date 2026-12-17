#Q19. Write a function that takes a string and returns whether it is a palindrome.

def palindrome(text):
    text = text.lower()

    if text == text[::-1]:
        return "Palindrome"
    else:
        return "Not a Palindrome"

print(palindrome("madam"))
   