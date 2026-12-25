#Create a class Book with title and author.
#Add a method to display book details.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print("Book Titel:", self.title)
        print("Book Author:", self.author)

b1 = Book("Python Programming:", "Guido")
b1.display()