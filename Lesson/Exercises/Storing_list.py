names_list = []

while len(names_list) < 5:
    user_input = input("Enter a person's name:")
    names_list.append(user_input)

print(names_list)

#Reverse and print
names_list.reverse()
print(names_list)

#Remove item

names_list.remove(names_list[2])

print(names_list)

