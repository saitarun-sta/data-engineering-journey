# types of writing the functions
# 1. Regular Function (def)

# The most common way.

# def greet():
#     print("Hello")
    
# greet()

# With parameters:

# def greet(name):
#     print(f"Hello {name}")

# greet("Sai")

# With a return value:

# def add(a, b):
#     return a + b

# result = add(10, 20)
# print(result)
# 2. Lambda (Anonymous Function)

# Used for small, one-line functions.

# square = lambda x: x * x

# print(square(5))

# Equivalent regular function:

# def square(x):
#     return x * x

# Example with sorted():

# students = [("Sai", 90), ("Ram", 85), ("Anu", 95)]

# students.sort(key=lambda student: student[1])

# print(students)
# 3. Generator Function

# Uses yield instead of return.

# def numbers():
#     yield 1
#     yield 2
#     yield 3

# for num in numbers():
#     print(num)

# Output:

# 1
# 2
# 3
# 4. Recursive Function

# A function that calls itself.

# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(5))
# 5. Nested Function

# A function inside another function.

# def outer():
#     def inner():
#         print("Inside inner")

#     inner()

# outer()
# 6. Function with Default Arguments
# def greet(name="Guest"):
#     print(f"Hello {name}")

# greet()
# greet("Sai")
# 7. Function with Variable Arguments (*args)

# Accepts any number of positional arguments.

# def add(*args):
#     return sum(args)

# print(add(1, 2))
# print(add(1, 2, 3, 4, 5))
# 8. Function with Keyword Arguments (**kwargs)

# Accepts any number of keyword arguments.

# def student(**kwargs):
#     print(kwargs)

# student(name="Sai", age=25)

# Output:

# {'name': 'Sai', 'age': 25}
# 9. Function with Type Hints

# Improves readability and helps IDEs.

# def add(a: int, b: int) -> int:
#     return a + b
# 10. Async Function

# Used for asynchronous programming.

# import asyncio

# async def hello():
#     print("Hello")

# asyncio.run(hello())
# 11. Class Method

# Works with the class itself.

# class Student:
#     school = "ABC"

#     @classmethod
#     def get_school(cls):
#         return cls.school

# print(Student.get_school())
# 12. Static Method

# Doesn't use the class or object.

# class Math:
#     @staticmethod
#     def add(a, b):
#         return a + b

# print(Math.add(10, 20))
# 13. Instance Method

# Uses self and works with object data.

# class Student:
#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print(self.name)

# s = Student("Sai")
# s.display()





