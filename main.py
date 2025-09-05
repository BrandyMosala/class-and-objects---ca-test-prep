"""
a) Define a class named Vehicle with attributes:
make, model, and year.
Include methods to set and get each attribute.(6 marks)
"""

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def set_make(self, make):
        self.make = make

    def set_model(self, model):
        self.model = model

    def set_year(self, year):
        self.year = year

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_year(self):
        return self.year

car = Vehicle("Toyota","Corolla", 2020)

#Get attributes
#print("Make:", car.get_make())
#print("Model:", car.get_model())
#print("Year:", car.get_year())

#Set new values
#car.set_make("Honda")
#car.set_model("Civic")
#car.set_year("2022")

#Update attributes
#print("Make", car.get_make())
#print("Model:", car.get_model())
#print("Year:", car.get_year())

#child class
class Car(Vehicle):
    def __init__(self, make,  model, year, electric):
        super().__init__(make, model, year) #call parent constructor
        self.electric = electric #new attribute

    #check if the car is electric
    def check_electric(self):
        if self.electric:
            return f"The {self.year} {self.make} {self.model} is an electric car"
        else:
            return f"{self.year} {self.make} {self.model} is not an electric car"


"""
2.4 Define a Python class Animal with an 
instance variable name and a method speak 
which prints a message. 
Then define 
two subclasses Dog and Cat that override 
the speak method to print "Woof!" and "Meow!" respectively.        (20 marks)
"""

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} its how it sounds")

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")


"""
3 Create a Python class called Book with the following attributes:

·         title: The title of the book.
·         author: The author of the book.
·         genre: The genre of the book.
·         year_published: The year the book was published.
The class should also have the following methods: __init__(self, title, author, genre, year_published): This constructor method initializes the attributes of the book object.
 display_book_info(): This method prints the title, author, genre, and year_published of the book object.
Create an instance of the Book class and call the display_book_info() method to display the information about the book.    
"""

class Book:
    def __init__(self, title, author, genre, year_published):
        self.title = title
        self.author = author
        self.genre = genre
        self.year_published = year_published

    def display_book_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")
        print(f"Year published: {self.year_published}")

my_book = Book("Bible - The Holy book", "God", "Spiritual", 0)

my_book.display_book_info()










