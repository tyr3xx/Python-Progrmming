# # iteration
# # fruits = ["apple", "banana", "Orange"]

# # for fruit in fruits:
# #     print(fruit)

# # Countries = ["Iceland", "Sausi Arabia", "Kuwait", "USA", "Nigeria", "United Kingdom", "Denmark", "France", "China", "Russia"]

# # for country in Countries:
# #     print(country)

# Range

 # for i in range(10, 101):
#     print(i)

 #Iteration over a string

 # for char in "Temi loves betty":
 #     print(char)

# break statement

# for i in range (10):
#     if i==5:
#         break
#     print(i)

#continue statement

# for i in range(10):
#     if i % 2 == 0:
#         continue
#     print(i)

 #Nested Loops

# for i in range(3):
#     for j in range(3):
#         print(f"i = {i}, j = {j}")    

#dictonary Loops

# person = {"name":"Tyrex", "age":25, "city":"Paris"}
# for key, value in person.items():
#     print(f"{key}:{value}")

# total = 0
# for i in range (1, 101):
#     total+=i
# print(total)        

# number = 5
# factorial = 1
# while number > 0:
#     factorial *= number
#     number *= 1
#     print(factorial)

for num in range(2, 51):
    is_prime = True
    for i in range(2, int(num**0.5)+1):
        if num%i == 0:
            is_prime = False
            break
        if is_prime:
            print(num)