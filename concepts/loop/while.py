grade = int(input("grade: "))

while grade < 0 or grade > 20:
    grade = int(input("AGAIN, grade: "))

print(f"Grade: {grade}")