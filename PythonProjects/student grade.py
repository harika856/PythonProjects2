


students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nEnter details for student {i+1}:")
    name = input("Name: ")
    grade = float(input("Grade: "))


    student = {"name": name, "grade": grade}
    students.append(student)

print("\n--- Student Details ---")
for s in students:
    print(f"Name: {s['name']}, Grade: {s['grade']}")


highest = max(students, key=lambda x: x['grade'])
average = sum(s['grade'] for s in students) / len(students)

print(f"\nTopper: {highest['name']} ({highest['grade']})")
print(f"Average Grade: {average:.2f}")

