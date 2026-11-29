
import csv
import os
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


print("====================================")
print(" STUDENT PERFORMANCE ANALYTICS SYSTEM")
print("====================================")


# ====================================
# STUDENT RECORDS
# ====================================

default_students = [
    ["Aarav", 85, 90],
    ["Riya", 92, 95],
    ["Karan", 35, 60],
    ["Sneha", 76, 88],
    ["Rahul", 45, 70]
]

students_file = "students.csv"
filename = "student_predictions.csv"

students = []

if os.path.exists(students_file) and os.path.getsize(students_file) > 0:

    with open(students_file, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if len(row) == 3:
                try:
                    students.append([
                        row[0],
                        float(row[1]),
                        float(row[2])
                    ])
                except ValueError:
                    continue

if not students:
    students = default_students.copy()

    with open(students_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Attendance"])
        writer.writerows(students)

print("Student records loaded successfully!")


# ====================================
# SAVE STUDENT RECORDS
# ====================================

def save_students():

    with open(students_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Attendance"])
        writer.writerows(students)


# ====================================
# MACHINE LEARNING MODEL
# ====================================

X = [
    [2, 40, 35], [3, 45, 38],
    [1, 30, 25], [4, 50, 40],
    [5, 60, 55], [6, 65, 60],
    [7, 70, 65], [8, 80, 75],
    [9, 85, 80], [10, 90, 88],
    [3, 35, 30], [2, 50, 45],
    [5, 55, 50], [6, 75, 70],
    [7, 80, 72], [8, 90, 85],
    [1, 25, 20], [4, 45, 35],
    [9, 95, 90], [10, 98, 95]
]

y = [
    0, 0, 0, 0, 1,
    1, 1, 1, 1, 1,
    0, 0, 1, 1, 1,
    1, 0, 0, 1, 1
]

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)


# ====================================
# MAIN MENU
# ====================================

while True:

    print("\n========== MAIN MENU ==========")
    print("1. View Student Records")
    print("2. Analyze Student Performance")
    print("3. Predict Student Result")
    print("4. View Saved Predictions")
    print("5. View Performance Bar Graph")
    print("6. View Pass vs Fail Pie Chart")
    print("7. View Attendance Analysis")
    print("8. Search Student by Name")
    print("9. Add New Student")
    print("10. Exit")
    print("11. Edit Student Record")
    print("12. Delete Student Record")
    print("13. Sort Students by Marks")
    print("14. Display Student Rankings")
    print("15. Generate Student Performance Report")
    print("16. Generate PDF Performance Report")
    print("17. View Student Performance Dashboard")
    print("18. Topper & Lowest Performer Analysis")
    print("19. Advanced Student Performance Visualization")
    print("20. Final Project Summary")

    choice = input("\nEnter your choice: ")


    # ====================================
    # OPTION 1: VIEW STUDENT RECORDS
    # ====================================

    if choice == "1":

        print("\nSTUDENT RECORDS")

        for student in students:
            print("----------------------")
            print("Name:", student[0])
            print("Marks:", student[1])
            print("Attendance:", student[2])


    # ====================================
    # OPTION 2: PERFORMANCE ANALYSIS
    # ====================================

    elif choice == "2":

        print("\nSTUDENT PERFORMANCE ANALYSIS")

        if not students:
            print("No student records available.")
            continue

        total_marks = 0

        for student in students:

            name = student[0]
            marks = student[1]
            total_marks += marks

            if marks >= 80:
                category = "Excellent"
            elif marks >= 60:
                category = "Good"
            else:
                category = "Needs Improvement"

            result = "PASS" if marks >= 40 else "FAIL"

            print("----------------------")
            print("Name:", name)
            print("Marks:", marks)
            print("Category:", category)
            print("Result:", result)

        average = total_marks / len(students)

        print("----------------------")
        print("Total Marks:", total_marks)
        print("Average Marks:", average)


    # ====================================
    # OPTION 3: MACHINE LEARNING PREDICTION
    # ====================================

    elif choice == "3":

        print("\nSTUDENT RESULT PREDICTION")

        try:
            study_hours = float(input("Enter study hours: "))
            attendance = float(input("Enter attendance percentage: "))
            previous_marks = float(input("Enter previous marks: "))

            if not (0 <= study_hours <= 24):
                print("Study hours must be between 0 and 24.")

            elif not (0 <= attendance <= 100):
                print("Attendance must be between 0 and 100.")

            elif not (0 <= previous_marks <= 100):
                print("Previous marks must be between 0 and 100.")

            else:
                new_student = [[
                    study_hours,
                    attendance,
                    previous_marks
                ]]

                prediction = model.predict(new_student)

                predicted_result = (
                    "PASS" if prediction[0] == 1 else "FAIL"
                )

                print("\nPredicted Result:", predicted_result)

                file_exists = os.path.exists(filename)

                with open(filename, "a", newline="") as file:

                    writer = csv.writer(file)

                    if not file_exists or os.path.getsize(filename) == 0:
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
                        predicted_result
                    ])

                print("Prediction saved successfully!")

        except ValueError:
            print("Please enter valid numeric values.")


    # ====================================
    # OPTION 4: VIEW SAVED PREDICTIONS
    # ====================================

    elif choice == "4":

        print("\nSAVED STUDENT PREDICTIONS")

        if os.path.exists(filename):

            with open(filename, "r", newline="") as file:
                reader = csv.reader(file)

                for row in reader:
                    print(" | ".join(row))

        else:
            print("No saved predictions found.")


    # ====================================
    # OPTION 5: PERFORMANCE BAR GRAPH
    # ====================================

    elif choice == "5":

        if not students:
            print("No student records available.")
            continue

        names = [student[0] for student in students]
        marks = [student[1] for student in students]

        plt.bar(names, marks)
        plt.title("Student Performance Analysis")
        plt.xlabel("Student Names")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.show()


    # ====================================
    # OPTION 6: PASS VS FAIL PIE CHART
    # ====================================

    elif choice == "6":

        if not students:
            print("No student records available.")
            continue

        pass_count = sum(1 for s in students if s[1] >= 40)
        fail_count = len(students) - pass_count

        plt.pie(
            [pass_count, fail_count],
            labels=["Pass", "Fail"],
            autopct="%1.1f%%"
        )

        plt.title("Pass vs Fail Students")
        plt.show()


    # ====================================
    # OPTION 7: ATTENDANCE ANALYSIS
    # ====================================

    elif choice == "7":

        print("\nSTUDENT ATTENDANCE ANALYSIS")

        if not students:
            print("No student records available.")
            continue

        total_attendance = 0

        for student in students:

            name = student[0]
            attendance = student[2]
            total_attendance += attendance

            if attendance >= 75:
                status = "Good Attendance"
            else:
                status = "Low Attendance"

            print("----------------------")
            print("Name:", name)
            print("Attendance:", attendance, "%")
            print("Status:", status)

        average_attendance = total_attendance / len(students)

        print("----------------------")
        print("Average Attendance:", average_attendance, "%")


    # ====================================
    # OPTION 8: SEARCH STUDENT
    # ====================================

    elif choice == "8":

        print("\nSTUDENT SEARCH")

        search_name = input("Enter student name: ").strip()
        found = False

        for student in students:

            if student[0].lower() == search_name.lower():

                name = student[0]
                marks = student[1]
                attendance = student[2]

                if marks >= 80:
                    category = "Excellent"
                elif marks >= 60:
                    category = "Good"
                else:
                    category = "Needs Improvement"

                result = "PASS" if marks >= 40 else "FAIL"

                status = (
                    "Good Attendance"
                    if attendance >= 75
                    else "Low Attendance"
                )

                print("\nStudent Found!")
                print("----------------------")
                print("Name:", name)
                print("Marks:", marks)
                print("Attendance:", attendance, "%")
                print("Category:", category)
                print("Result:", result)
                print("Attendance Status:", status)

                found = True
                break

        if not found:
            print("Student not found!")


    # ====================================
    # OPTION 9: ADD NEW STUDENT
    # ====================================

    elif choice == "9":

        print("\nADD NEW STUDENT")

        name = input("Enter student name: ").strip()

        if not name:
            print("Student name cannot be empty!")

        elif any(s[0].lower() == name.lower() for s in students):
            print("Student already exists!")

        else:
            try:
                marks = float(input("Enter student marks: "))
                attendance = float(input("Enter attendance percentage: "))

                if not (0 <= marks <= 100):
                    print("Marks must be between 0 and 100.")

                elif not (0 <= attendance <= 100):
                    print("Attendance must be between 0 and 100.")

                else:
                    students.append([name, marks, attendance])
                    save_students()

                    print("\nStudent added successfully!")
                    print("Student record saved permanently!")

            except ValueError:
                print("Please enter valid numeric values.")


    # ====================================
    # OPTION 10: EXIT
    # ====================================

    elif choice == "10":

        print("\nThank you for using our system!")
        break


    # ====================================
    # OPTION 11: EDIT STUDENT RECORD
    # ====================================

    elif choice == "11":

        print("\nEDIT STUDENT RECORD")

        search_name = input("Enter student name to edit: ").strip()
        found = False

        for student in students:

            if student[0].lower() == search_name.lower():

                found = True

                print("\nStudent Found!")
                print("Current Name:", student[0])
                print("Current Marks:", student[1])
                print("Current Attendance:", student[2])

                new_name = input("Enter new name: ").strip()

                try:
                    new_marks = float(input("Enter new marks: "))
                    new_attendance = float(input("Enter new attendance: "))

                    if not new_name:
                        print("Name cannot be empty.")

                    elif any(
                        s[0].lower() == new_name.lower() and s is not student
                        for s in students
                    ):
                        print("Another student already has this name.")

                    elif not (0 <= new_marks <= 100):
                        print("Marks must be between 0 and 100.")

                    elif not (0 <= new_attendance <= 100):
                        print("Attendance must be between 0 and 100.")

                    else:
                        student[0] = new_name
                        student[1] = new_marks
                        student[2] = new_attendance

                        save_students()

                        print("\nStudent record updated successfully!")

                except ValueError:
                    print("Please enter valid numeric values.")

                break

        if not found:
            print("Student not found!")


    # ====================================
    # OPTION 12: DELETE STUDENT RECORD
    # ====================================

    elif choice == "12":

        print("\nDELETE STUDENT RECORD")

        delete_name = input("Enter student name to delete: ").strip()
        found = False

        for student in students:

            if student[0].lower() == delete_name.lower():

                found = True

                print("\nStudent Found!")
                print("Name:", student[0])
                print("Marks:", student[1])
                print("Attendance:", student[2], "%")

                confirm = input(
                    "Are you sure you want to delete? (yes/no): "
                )

                if confirm.lower() == "yes":
                    students.remove(student)
                    save_students()
                    print("\nStudent deleted successfully!")

                else:
                    print("Deletion cancelled.")

                break

        if not found:
            print("Student not found!")


    # ====================================
    # OPTION 13: SORT STUDENTS BY MARKS
    # ====================================

    elif choice == "13":

        print("\nSTUDENTS SORTED BY MARKS")

        if not students:
            print("No student records available.")
            continue

        sorted_students = sorted(
            students,
            key=lambda student: student[1],
            reverse=True
        )

        for student in sorted_students:
            print("----------------------")
            print("Name:", student[0])
            print("Marks:", student[1])
            print("Attendance:", student[2])


    # ====================================
    # OPTION 14: STUDENT RANKING
    # ====================================

    elif choice == "14":

        print("\nSTUDENT RANKING")

        if not students:
            print("No student records available.")
            continue

        ranked_students = sorted(
            students,
            key=lambda student: student[1],
            reverse=True
        )

        for index, student in enumerate(ranked_students, start=1):
            print("----------------------")
            print("Rank:", index)
            print("Name:", student[0])
            print("Marks:", student[1])
            print("Attendance:", student[2])


    # ====================================
    # OPTION 15: CSV PERFORMANCE REPORT
    # ====================================

    elif choice == "15":

        print("\n====================================")
        print(" GENERATE STUDENT PERFORMANCE REPORT")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        sorted_students = sorted(
            students,
            key=lambda student: student[1],
            reverse=True
        )

        report_file = "student_performance_report.csv"

        with open(report_file, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Rank",
                "Student Name",
                "Marks",
                "Attendance",
                "Performance Category",
                "Result"
            ])

            for rank, student in enumerate(sorted_students, start=1):

                name = student[0]
                marks = student[1]
                attendance = student[2]

                if marks >= 80:
                    category = "Excellent"
                elif marks >= 60:
                    category = "Good"
                else:
                    category = "Needs Improvement"

                result = "PASS" if marks >= 40 else "FAIL"

                writer.writerow([
                    rank,
                    name,
                    marks,
                    attendance,
                    category,
                    result
                ])

        print("\nStudent Performance Report Generated Successfully!")
        print("File Name:", report_file)
        print("Total Students:", len(students))
        print("Report saved in your project folder.")


    # ====================================
    # OPTION 16: PDF PERFORMANCE REPORT
    # ====================================

    elif choice == "16":

        print("\n====================================")
        print(" GENERATE PDF PERFORMANCE REPORT")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        sorted_students = sorted(
            students,
            key=lambda student: student[1],
            reverse=True
        )

        pdf_file = "student_performance_report.pdf"

        pdf = SimpleDocTemplate(pdf_file, pagesize=A4)

        elements = []
        styles = getSampleStyleSheet()

        title = Paragraph(
            "STUDENT PERFORMANCE ANALYTICS REPORT",
            styles["Title"]
        )

        elements.append(title)
        elements.append(Spacer(1, 20))

        total_marks = sum(s[1] for s in students)
        average_marks = total_marks / len(students)

        pass_count = sum(1 for s in students if s[1] >= 40)
        fail_count = len(students) - pass_count

        summary = Paragraph(
            "Total Students: " + str(len(students)) +
            "<br/>Average Marks: " + str(round(average_marks, 2)) +
            "<br/>Passed Students: " + str(pass_count) +
            "<br/>Failed Students: " + str(fail_count),
            styles["Normal"]
        )

        elements.append(summary)
        elements.append(Spacer(1, 20))

        data = [[
            "Rank", "Name", "Marks",
            "Attendance", "Category", "Result"
        ]]

        for rank, student in enumerate(sorted_students, start=1):

            name = student[0]
            marks = student[1]
            attendance = student[2]

            if marks >= 80:
                category = "Excellent"
            elif marks >= 60:
                category = "Good"
            else:
                category = "Needs Improvement"

            result = "PASS" if marks >= 40 else "FAIL"

            data.append([
                str(rank),
                name,
                str(marks),
                str(attendance) + "%",
                category,
                result
            ])

        table = Table(
            data,
            colWidths=[35, 75, 50, 65, 145, 55],
            repeatRows=1
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.whitesmoke, colors.lightgrey])
        ]))

        elements.append(table)
        pdf.build(elements)

        print("\nPDF Report Generated Successfully!")
        print("File Name:", pdf_file)
        print("Total Students:", len(students))
        print("Average Marks:", round(average_marks, 2))
        print("Passed Students:", pass_count)
        print("Failed Students:", fail_count)


    # ====================================
    # OPTION 17: STUDENT PERFORMANCE DASHBOARD
    # ====================================

    elif choice == "17":

        print("\n====================================")
        print(" STUDENT PERFORMANCE DASHBOARD")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        names = [s[0] for s in students]
        marks = [s[1] for s in students]
        attendance = [s[2] for s in students]

        pass_count = sum(1 for s in students if s[1] >= 40)
        fail_count = len(students) - pass_count

        average_marks = sum(marks) / len(marks)
        average_attendance = sum(attendance) / len(attendance)

        plt.figure(figsize=(12, 8))

        plt.subplot(2, 2, 1)
        plt.bar(names, marks)
        plt.title("Student Marks")
        plt.xlabel("Student Names")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.xticks(rotation=30)

        plt.subplot(2, 2, 2)
        plt.bar(names, attendance)
        plt.title("Student Attendance")
        plt.xlabel("Student Names")
        plt.ylabel("Attendance (%)")
        plt.ylim(0, 100)
        plt.xticks(rotation=30)

        plt.subplot(2, 2, 3)
        plt.pie(
            [pass_count, fail_count],
            labels=["Pass", "Fail"],
            autopct="%1.1f%%",
            startangle=90
        )
        plt.title("Pass vs Fail Students")

        plt.subplot(2, 2, 4)
        plt.bar(
            ["Average Marks", "Average Attendance"],
            [average_marks, average_attendance]
        )
        plt.title("Overall Class Performance")
        plt.ylabel("Percentage")
        plt.ylim(0, 100)

        plt.suptitle(
            "STUDENT PERFORMANCE ANALYTICS DASHBOARD",
            fontsize=15
        )

        plt.tight_layout(rect=[0, 0, 1, 0.95])

        print("Total Students:", len(students))
        print("Average Marks:", round(average_marks, 2))
        print("Average Attendance:", round(average_attendance, 2), "%")
        print("Passed Students:", pass_count)
        print("Failed Students:", fail_count)

        plt.savefig(
            "student_dashboard.png",
            dpi=300,
            bbox_inches="tight"
        )

        print("\nDashboard saved as student_dashboard.png")
        plt.show()


    # ====================================
    # OPTION 18: TOPPER & LOWEST PERFORMER
    # ====================================

    elif choice == "18":

        print("\n====================================")
        print(" TOPPER & LOWEST PERFORMER ANALYSIS")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        topper = max(students, key=lambda s: s[1])

        lowest_performer = min(
            students,
            key=lambda s: s[1]
        )

        difference = topper[1] - lowest_performer[1]

        print("\nCLASS TOPPER")
        print("----------------------")
        print("Name:", topper[0])
        print("Marks:", topper[1])
        print("Attendance:", topper[2], "%")

        print("\nLOWEST PERFORMER")
        print("----------------------")
        print("Name:", lowest_performer[0])
        print("Marks:", lowest_performer[1])
        print("Attendance:", lowest_performer[2], "%")

        print("\nMARKS DIFFERENCE:", difference)
        print("\nAnalysis completed successfully!")


    # ====================================
    # OPTION 19: ADVANCED VISUALIZATION
    # ====================================

    elif choice == "19":

        print("\n====================================")
        print(" ADVANCED PERFORMANCE VISUALIZATION")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        names = [s[0] for s in students]
        marks = [s[1] for s in students]
        attendance = [s[2] for s in students]

        average_marks = sum(marks) / len(marks)

        topper = max(students, key=lambda s: s[1])

        categories = []

        for student in students:

            if student[1] >= 80:
                categories.append("Excellent")

            elif student[1] >= 60:
                categories.append("Good")

            else:
                categories.append("Needs Improvement")

        plt.figure(figsize=(14, 5))

        plt.subplot(1, 3, 1)
        plt.scatter(marks, attendance)

        plt.title("Marks vs Attendance")
        plt.xlabel("Marks")
        plt.ylabel("Attendance (%)")
        plt.xlim(0, 100)
        plt.ylim(0, 100)

        for i, name in enumerate(names):
            plt.annotate(name, (marks[i], attendance[i]))

        plt.subplot(1, 3, 2)

        category_counts = [
            categories.count("Excellent"),
            categories.count("Good"),
            categories.count("Needs Improvement")
        ]

        plt.bar(
            ["Excellent", "Good", "Needs Improvement"],
            category_counts
        )

        plt.title("Performance Categories")
        plt.ylabel("Number of Students")
        plt.xticks(rotation=20)

        plt.subplot(1, 3, 3)

        bar_colors = [
            "orange" if student[0] == topper[0] else "steelblue"
            for student in students
        ]

        plt.bar(names, marks, color=bar_colors)

        plt.axhline(
            average_marks,
            linestyle="--",
            label="Average Marks"
        )

        plt.title("Student Marks & Class Topper")
        plt.xlabel("Students")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.xticks(rotation=30)
        plt.legend()

        plt.suptitle(
            "ADVANCED STUDENT PERFORMANCE ANALYSIS",
            fontsize=15
        )

        plt.tight_layout()

        plt.savefig(
            "advanced_performance_analysis.png",
            dpi=300,
            bbox_inches="tight"
        )

        print("\nAdvanced analysis completed!")
        print("Class Average:", round(average_marks, 2))
        print("Class Topper:", topper[0])
        print("Topper Marks:", topper[1])
        print("Graph saved as advanced_performance_analysis.png")

        plt.show()


    # ====================================
    # OPTION 20: FINAL PROJECT SUMMARY
    # ====================================

    elif choice == "20":

        print("\n====================================")
        print(" FINAL PROJECT SUMMARY")
        print("====================================")

        if not students:
            print("No student records available.")
            continue

        total_students = len(students)

        total_marks = sum(
            student[1] for student in students
        )

        average_marks = total_marks / total_students

        total_attendance = sum(
            student[2] for student in students
        )

        average_attendance = total_attendance / total_students

        pass_count = sum(
            1 for student in students if student[1] >= 40
        )

        fail_count = total_students - pass_count

        topper = max(
            students,
            key=lambda student: student[1]
        )

        lowest_performer = min(
            students,
            key=lambda student: student[1]
        )

        if average_marks >= 80:
            overall_performance = "Excellent"

        elif average_marks >= 60:
            overall_performance = "Good"

        elif average_marks >= 40:
            overall_performance = "Average"

        else:
            overall_performance = "Needs Improvement"

        print("\nSTUDENT STATISTICS")
        print("------------------------------------")
        print("Total Students:", total_students)
        print("Total Marks:", total_marks)
        print("Average Marks:", round(average_marks, 2))
        print("Average Attendance:", round(average_attendance, 2), "%")

        print("\nPASS AND FAIL ANALYSIS")
        print("------------------------------------")
        print("Passed Students:", pass_count)
        print("Failed Students:", fail_count)

        print("\nTOPPER DETAILS")
        print("------------------------------------")
        print("Topper Name:", topper[0])
        print("Topper Marks:", topper[1])
        print("Topper Attendance:", topper[2], "%")

        print("\nLOWEST PERFORMER DETAILS")
        print("------------------------------------")
        print("Student Name:", lowest_performer[0])
        print("Student Marks:", lowest_performer[1])
        print("Student Attendance:", lowest_performer[2], "%")

        print("\nOVERALL CLASS PERFORMANCE")
        print("------------------------------------")
        print("Class Performance:", overall_performance)

        print("\n====================================")
        print(" PROJECT SUMMARY GENERATED SUCCESSFULLY!")
        print("====================================")


    # ====================================
    # INVALID CHOICE
    # ====================================

    else:
        print("Invalid choice! Please try again.")
