
print("====================================")
print(" STUDENT PERFORMANCE ANALYTICS")
print("====================================")

print("Welcome to Student Performance System")

student_name = "Aish"
marks = 85
attendance = 90

print("Student Name:", student_name)
print("Marks:", marks)
print("Attendance:", attendance)

if marks >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")

students = [
    ["Aarav", 85, 90],
    ["Riya", 92, 95],
    ["Karan", 35, 60],
    ["Sneha", 76, 88],
    ["Rahul", 45, 70]
]

print("\nSTUDENT RECORDS")

for student in students:
    print(student)

total_marks = 0
passed_students = 0
failed_students = 0

for student in students:

    marks = student[1]

    total_marks = total_marks + marks

    if marks >= 40:
        passed_students = passed_students + 1
    else:
        failed_students = failed_students + 1

average = total_marks / len(students)

print("\nSTUDENT PERFORMANCE ANALYSIS")

print("Total Marks:", total_marks)
print("Average Marks:", average)
print("Passed Students:", passed_students)
print("Failed Students:", failed_students)

students = [
    ["Aarav", 85, 90],
    ["Riya", 92, 95],
    ["Karan", 35, 60],
    ["Sneha", 76, 88],
    ["Rahul", 45, 70]
]

print("\nSTUDENT RECORDS")

for student in students:
    print(student)

print("\nSTUDENT PERFORMANCE ANALYSIS")

for student in students:
    name = student[0]
    marks = student[1]
    attendance = student[2]

    average = marks

    if average >= 40:
        result = "PASS"
    else:
        result = "FAIL"

    print("-------------------------")
    print("Name:", name)
    print("Marks:", marks)
    print("Attendance:", attendance)
    print("Average:", average)
    print("Result:", result)

print("\nSTUDENT PERFORMANCE CATEGORIES")

for student in students:
    name = student[0]
    marks = student[1]

    if marks >= 80:
        category = "Excellent"

    elif marks >= 60:
        category = "Good"

    else:
        category = "Needs Improvement"

    print(name, ":", category)

import matplotlib.pyplot as plt

names = []
marks = []

for student in students:
    names.append(student[0])
    marks.append(student[1])

plt.bar(names, marks)

plt.title("Student Performance Analysis")
plt.xlabel("Student Names")
plt.ylabel("Marks")

plt.ylim(0, 100)

plt.show()

pass_count = 0
fail_count = 0

for student in students:
    if student[1] >= 40:
        pass_count += 1
    else:
        fail_count += 1

labels = ["Pass", "Fail"]
values = [pass_count, fail_count]

plt.figure(figsize=(6, 6))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Students")
plt.show()

print("\nDATA VALIDATION")

for student in students:

    name = student[0]
    marks = student[1]
    attendance = student[2]

    if name == "":
        print("Invalid student name")

    elif marks < 0 or marks > 100:
        print(name, "- Invalid marks")

    elif attendance < 0 or attendance > 100:
        print(name, "- Invalid attendance")

    else:
        print(name, "- Valid Record")

# MACHINE LEARNING MODEL

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Sample training data
# [Study Hours, Attendance, Previous Marks]

X = [
    [2, 40, 35],
    [3, 45, 38],
    [1, 30, 25],
    [4, 50, 40],
    [5, 60, 55],
    [6, 65, 60],
    [7, 70, 65],
    [8, 80, 75],
    [9, 85, 80],
    [10, 90, 88],
    [3, 35, 30],
    [2, 50, 45],
    [5, 55, 50],
    [6, 75, 70],
    [7, 80, 72],
    [8, 90, 85],
    [1, 25, 20],
    [4, 45, 35],
    [9, 95, 90],
    [10, 98, 95]
]

# Results: 0 = Fail, 1 = Pass

y = [
    0, 0, 0, 0, 1,
    1, 1, 1, 1, 1,
    0, 0, 1, 1, 1,
    1, 0, 0, 1, 1
]

# Split data into training and testing

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Create model

model = DecisionTreeClassifier(random_state=42)

# Train model

model.fit(X_train, y_train)

# Test model

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMACHINE LEARNING RESULTS")
print("Model trained successfully!")
print("Model Accuracy:", accuracy * 100, "%")

# NEW STUDENT PREDICTION

print("\nNEW STUDENT PERFORMANCE PREDICTION")

study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))
previous_marks = float(input("Enter previous marks: "))

# Make prediction

new_student = [[study_hours, attendance, previous_marks]]

result = model.predict(new_student)

if result[0] == 1:
    print("Predicted Result: PASS")
else:
    print("Predicted Result: FAIL")

import csv
import os

# SAVE STUDENT PREDICTION

file_exists = os.path.exists("student_predictions.csv")

with open("student_predictions.csv", "a", newline="") as file:

    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Study Hours",
            "Attendance",
            "Previous Marks",
            "Predicted Result"
        ])

    writer.writerow([
        study_hours,
        attendance,
        previous_marks,
        "PASS" if result[0] == 1 else "FAIL"
    ])

print("Student prediction saved successfully!")