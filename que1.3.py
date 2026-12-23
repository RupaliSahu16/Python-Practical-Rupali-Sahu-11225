students = []

n = int(input("Heyy! Enter the number of students: "))

for i in range(n):
    print("\nEnter details of student", i + 1)

    roll = int(input("Enter roll number: "))
    name = input("Enter student name: ")

    marks = []

    for j in range(4):
        mark = float(input("Enter marks in subject " + str(j + 1) + ": "))
        marks.append(mark)

    students.append((roll, name, tuple(marks)))

students = tuple(students)

results = []
subject_total = [0, 0, 0, 0]
passed = 0

for student in students:
    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    print("\n===== STUDENT REPORT =====")
    print("Hey", name + "!")
    print("Roll Number:", roll)
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)

    if all(mark >= 40 for mark in marks):
        passed += 1
        print("Yeahh! Congratulations, you passed! 🎉")
    else:
        print("Don't worry! Keep learning, you've got this!")

    for i in range(4):
        subject_total[i] += marks[i]

    results.append((name, total, percentage, grade))

topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n========== CLASS REPORT ==========")

print("Woohoo! Our class topper is:", topper[0])
print("Topper's Percentage:", topper[2], "%")

print("\nLowest Scorer:", lowest[0])
print("Percentage:", lowest[2], "%")

print("\n===== SUBJECT-WISE AVERAGES =====")

for i in range(4):
    print("Subject", i + 1, ":", subject_total[i] / n)

print("\nStudents passing all subjects:", passed)

ranked = tuple(sorted(results, key=lambda x: x[2], reverse=True))

print("\n===== FINAL STUDENT RANKING =====")

for i, student in enumerate(ranked):
    print(i + 1, ".", student[0], "-", student[2], "%", "| Grade:", student[3])

print("\nThat's a wrap! Keep learning and keep growing! ✨")