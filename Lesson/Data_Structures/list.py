fruits = ["Mango", "Orange", "Apple", "Pineapple"]

cities = ["Ilorin", "Ikeja", "Ibadan", "Kano"]

numbers = [1,3,4,2,9,6]

print(fruits[2]) #Indexation
print(fruits[0])

fruits[1] = "Berry"
print (fruits)

fruits.append("Cherry")
print(fruits)

print(fruits.count("Pawpaw"))

numbers.sort()

print(numbers)

numbers.sort(reverse=True)

print(numbers)

numbers_1 = [10,30,80,40,20,70]
numbers_1.reverse()
print(numbers_1)

new_numbers = numbers_1.copy()
print(new_numbers)