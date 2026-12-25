#Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details.

class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title, author):
       self.title = title
       self.author = author

    def display(self):
        print("Book Title:", self.title)
        print("Author Name:", self.author.name)

a1 = Author("Robert Kiyosaki")
b1 = Book("Rich Dad Poor Dad", a1)

b1.display()