def grade_gpa(marks):
    if marks >= 80:
        return "A+", 5.00
    elif marks >= 70:
        return "A", 4.00
    elif marks >= 60:
        return "A-", 3.50
    elif marks >= 50:
        return "B", 3.00
    elif marks >= 40:
        return "C", 2.00
    elif marks >= 33:
        return "D", 1.00
    else:
        return "F", 0.00


def read_student_count():
    while True:
        try:
            return int(input("How many students? "))
        except ValueError:
            print("Please enter a number.")


def read_marks(name):
    while True:
        try:
            marks = int(input(f"Marks for {name}: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if 0 <= marks <= 100:
            return marks

        print("Marks must be between 0 and 100.")


n = read_student_count()

if n <= 0:
    print("No students")
else:
    total = 0
    highest = -1
    lowest = 101
    highest_name = ""
    lowest_name = ""
    pass_count = 0
    fail_count = 0
    a_plus_count = 0

    print(f"{'Name':<10} {'Marks':<6} {'Grade':<5} GPA")

    for i in range(n):
        name = input(f"Student {i + 1} name: ")
        marks = read_marks(name)
        grade, gpa = grade_gpa(marks)

        print(f"{name:<10} {marks:<6} {grade:<5} {gpa:.2f}")

        total += marks

        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

        if marks >= 33:
            pass_count += 1
        else:
            fail_count += 1

        if grade == "A+":
            a_plus_count += 1

    average = total / n

    print(f"Average: {average:.2f}")
    print(f"Highest: {highest_name} ({highest})")
    print(f"Lowest: {lowest_name} ({lowest})")
    print(f"Pass: {pass_count}, Fail: {fail_count}")
    print(f"A+: {a_plus_count}")
