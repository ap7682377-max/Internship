#Q18. Write a function that takes a string and returns the count of vowels in the string.

def count_vowels(text):
    count = 0

    for ch in text:
        if ch.lower() in "aieou":
            count = count + 1

    return count

print("Vowels =", count_vowels("Hello World"))