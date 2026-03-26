import matplotlib.pyplot as plt
import seaborn as sns

# Student data using dictionary
students = {
    "Nayana": 85,
    "Rahul": 78,
    "Sneha": 92,
    "Arjun": 74,
    "Meena": 88
}

# Finding topper
topper = max(students, key=students.get)

# Calculating average
average = sum(students.values()) / len(students)

# Assigning grades
grades = {}
for name, marks in students.items():
    if marks >= 90:
        grades[name] = "A"
    elif marks >= 75:
        grades[name] = "B"
    else:
        grades[name] = "C"

# Printing results
print("Topper:", topper)
print("Average Marks:", average)
print("Grades:", grades)

# Data Visualization
names = list(students.keys())
marks = list(students.values())

sns.barplot(x=names, y=marks)
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()