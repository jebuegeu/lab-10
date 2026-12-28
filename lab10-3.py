with open("students.txt", "r", encoding="utf-8") as file:
    students = []

    for line in file:
        name, grade = line.strip().split(",")
        students.append((name, int(grade)))

if students:
    average = sum(grade for name, grade in students) / len(students)

    print("Средний балл группы:", round(average, 2))

    print("Отличники:")
    for name, grade in students:
        if grade == 5:
            print(name)