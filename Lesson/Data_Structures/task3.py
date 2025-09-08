courses = {
    "Python": ["Alice", "Bob"], 
    "Data Science": ["Charlie", "Alice" ]
}

for key, value in courses.items():
    print(key, end=":")
    for student in value:
        print(student, end= ",")
    print()    