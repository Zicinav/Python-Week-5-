# ================================
# Assignment 1: Custom Class 🏗️
# ================================

class Book:
    def __init__(self, title, author, pages, price):
        # attributes
        self.title = title
        self.author = author
        self.pages = pages
        self._price = price   # protected attribute (encapsulation)

    # method to display details
    def get_details(self):
        return f"📖 '{self.title}' by {self.author}, {self.pages} pages"

    # getter for price (encapsulation)
    def get_price(self):
        return f"💰 Price: ${self._price}"

    # method to apply discount
    def apply_discount(self, percent):
        self._price -= self._price * (percent / 100)
        return f"Discount applied! New price: ${self._price:.2f}"


# Inherited class
class EBook(Book):
    def __init__(self, title, author, pages, price, file_size):
        super().__init__(title, author, pages, price)  # call parent constructor
        self.file_size = file_size

    # overriding method (polymorphism)
    def get_details(self):
        return f"💻 E-Book: '{self.title}' by {self.author}, {self.pages} pages, File Size: {self.file_size}MB"


# Example usage
print("=== Assignment 1: Book Class ===")
book1 = Book("Python Basics", "John Doe", 300, 25)
print(book1.get_details())
print(book1.get_price())
print(book1.apply_discount(20))

ebook1 = EBook("Learn OOP", "Jane Smith", 200, 15, 5)
print(ebook1.get_details())
print(ebook1.get_price())


# ================================
# Activity 2: Polymorphism 🎭
# ================================

class Animal:
    def move(self):
        return "The animal moves..."

class Dog(Animal):
    def move(self):
        return "🐕 The dog runs on four legs!"

class Bird(Animal):
    def move(self):
        return "🐦 The bird flies in the sky!"

class Fish(Animal):
    def move(self):
        return "🐟 The fish swims in the water!"


print("\n=== Activity 2: Polymorphism ===")
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    print(animal.move())
