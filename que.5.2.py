import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Karan", "Sneha", "Rahul", "Priya", "Arjun", "Neha",
             "Rohit", "Ananya", "Kabir", "Isha", "Varun", "Meera", "Dev",
             "Pooja", "Aryan", "Tanya", "Raj", "Simran"],
    "Python": [85, 90, 76, 95, 60, 88, 72, 91, 55, 80, 68, 93, 74, 86, 45, 82, 78, 89, 65, 96],
    "Java": [80, 92, 70, 89, 65, 85, 75, 94, 58, 82, 72, 90, 78, 84, 48, 86, 73, 91, 62, 95],
    "DBMS": [78, 88, 82, 92, 55, 90, 68, 87, 60, 85, 70, 95, 76, 89, 42, 80, 75, 93, 66, 97],
    "Maths": [90, 85, 72, 96, 62, 82, 78, 89, 50, 88, 65, 91, 80, 84, 46, 79, 74, 87, 68, 94],
    "English": [82, 91, 80, 88, 70, 86, 75, 93, 65, 84, 72, 89, 78, 90, 55, 83, 76, 92, 69, 96]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df)

print("\nSubject Averages:")
avg = df[subjects].mean()
print(avg)

print("\nGrade Distribution:")
grades = df["Grade"].value_counts()
print(grades)

print("\nCreating charts...")

plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg, label="Average Marks")

for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             round(bar.get_height(), 2), ha="center")

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")
plt.savefig("subject_average.png", dpi=300)
plt.show()

plt.figure(figsize=(7, 7))
explode = [0.1 if i == grades.values.argmax() else 0 for i in range(len(grades))]

plt.pie(grades.values, labels=grades.index, autopct="%1.1f%%",
        explode=explode, startangle=90)

plt.title("Student Grade Distribution")
plt.legend(grades.index, title="Grades")
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel