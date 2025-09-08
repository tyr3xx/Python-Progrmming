#parameterless function
# def greet():
#     print("Hello, World!")

# greet()   

#parameterised function

# def greet(name):
#     print(f"Hello, {name}")

# greet("Seyi")    

# def add(a,b):
#     return a+b


# print( add(3,10))

# def subtract(a, b):
#     return a - b

# print(subtract(3,4))

# def multiply(a, b):
#     return a*b

# print(multiply(5, 2))


# def numbers(num1, num2, num3):
#     print(num3)

# numbers(num1= 2, num2= 1, num3= 10) 

# def power(base, exponent=2):
#     return base**exponent

# print(power(3))
# print(power)

#Variable-length Arguments

# def add_all(*args):
#     return sum(args)

# print(add_all(1,2,3))

# def display_names(*names):
#     for name in names:
#         print(name) 

# display_names("Tyrex", "rickdex", )    

# def print_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}:{value}")

# print_info(name="Alice", age=25)        


# x = 10
# def my_function():
#     global x
#     x = 20
#     print(x)

# my_function()
# print(x)    

# greet  = lambda name: f"Good morning, {name}"
# print(greet("habibi"))
from functools import reduce
number = [1,2,3,4,5]

squares = list(map(lambda x:x**2, number))
print(squares)

evens = list(filter(lambda x:x%2 == 0 , number))
print(evens)
