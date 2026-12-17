EXCEPTION HANDLING

try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")


FILE HANDLING

1. 
   file = open("sample.txt", "w")

   file.write("Hello Python!\n")
   file.write("Learning File Handling")

   file.close()

   print("File created successfully")

2.
   file = open("sample.txt", "a")

   file.write("\nWelcome to Python")

   file.close()

   print("Data added successfully")



CLASSES AND OBJECT

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Jothika", 21)

ITERATORS


numbers = [10, 20, 30, 40]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))


GENERATORS

def numbers():
    yield 10
    yield 20
    yield 30
    yield 40

result = numbers()

print(next(result))
print(next(result))
print(next(result))
print(next(result))



DECORATORS

def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def hello():
    print("Hello Python")


hello()


s1.display()


