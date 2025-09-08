students = [
    {"name": "Alice", "Math": 85, "Science": 90, "English": 78},
    {"name": "John", "Math": 65, "Science": 80, "English": 72},
    {"name": "Jonathan", "Math": 55, "Science": 70, "English": 68},
]

for student in students:
    print(f"Name: {student['name']}")
    # Filter only scores
    scores = {k: v for k, v in student.items() if k != "name"}
    total = sum(scores.values())
    average = total / len(scores)
    print(f"Total Score: {total}")
    print(f"Average Score: {average:.2f}")
    print("-" * 20)
