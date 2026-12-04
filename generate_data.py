
import csv
import random

departments = ["AI&DS", "CSE", "ECE", "ME", "CIVIL"]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "student_id",
        "name",
        "department",
        "attendance",
        "marks",
        "result"
    ])

    for i in range(1, 20001):
        attendance = random.randint(40, 100)
        marks = random.randint(20, 100)

        result = "Pass" if marks >= 35 else "Fail"

        writer.writerow([
            i,
            f"Student_{i}",
            random.choice(departments),
            attendance,
            marks,
            result
        ])

print("Student dataset created successfully!")
print("Total student records: 20000")
