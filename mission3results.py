import sys

sys.stdout.reconfigure(encoding="utf-8")

print("স্বাগতম")
print("আমার নাম ইলিয়াস আহমেদ")
print("বাংলা লেখা ঠিকমতো দেখা যাচ্ছে")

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
            return int(input("কতজন শিক্ষার্থী? "))
        except ValueError:
            print("শুধু সংখ্যা দিন।")


def read_marks(name):
    while True:
        try:
            marks = int(input(f"{name}-এর নম্বর: "))
        except ValueError:
            print("শুধু সংখ্যা দিন।")
            continue

        if 0 <= marks <= 100:
            return marks

        print("নম্বর 0 থেকে 100-এর মধ্যে দিন।")


n = read_student_count()

if n <= 0:
    print("কোনো শিক্ষার্থী নেই")
else:
    total = 0
    highest = -1
    lowest = 101
    highest_name = ""
    lowest_name = ""
    pass_count = 0
    fail_count = 0
    a_plus_count = 0

    print(f"{'নাম':<10} {'নম্বর':<6} {'গ্রেড':<5} GPA")

    for i in range(n):
        name = input(f"{i + 1} নম্বর শিক্ষার্থীর নাম: ")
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

    print(f"গড়: {average:.2f}")
    print(f"সর্বোচ্চ: {highest_name} ({highest})")
    print(f"সর্বনিম্ন: {lowest_name} ({lowest})")
    print(f"পাস: {pass_count} জন, ফেল: {fail_count} জন")
    print(f"A+: {a_plus_count} জন")
