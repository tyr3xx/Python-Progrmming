person = {
    "name":"john",
    "age":30,
    "city":"New York"
}

print(person["name"])

person1 = dict(name ="Seyi", age = 18, city = "LA")
print(person1["name"])
print(person.get("names", "Wrong Input"))

#Get Keys
print(person.keys())

#Get Values
print(person.values())

#Remove a key
person.pop("age")

print(person)

update_dict ={
    "age":25,
    "job":" Software Engineering"
}

person.update(update_dict)
print(person)

#Loop through keys
for key in person:
    print(key)

#Loop through keys and values
for key, value in person.items():
    print(f"{key} => {value}")

#Loop through values
for value in person.values():
    print(value)    

print(person1)

person1.clear()

print(person1)
