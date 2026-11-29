
import csv
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle,
    Paragraph, Spacer
)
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

    try:
        df_loaded = pd.read_csv(students_file)

        required_columns = ["Name", "Marks", "Attendance"]

        if all(column in df_loaded.columns for column in required_columns):

            df_loaded = df_loaded[required_columns].dropna()

            students = [
                [
                    str(row["Name"]),
                    float(row["Marks"]),
                    float(row["Attendance"])
                ]
                for _, row in df_loaded.iterrows()
            ]

    except (ValueError, pd.errors.ParserError, KeyError):
        print("Existing CSV could not be read. Loading default records.")

if not students:
    students = default_students.copy()

    pd.DataFrame(
        students,
        columns=["Name", "Marks", "Attendance"]
    ).to_csv(students_file, index=False)

print("Student records loaded successfully!")
print("Pandas and NumPy initialized successfully!")


# ====================================
# DATAFRAME HELPER
# ====================================

def get_dataframe():

    return pd.DataFrame(
        students,
        columns=["Name", "Marks", "Attendance"]
    )


# ====================================
# SAVE STUDENT RECORDS
# ====================================

def save_students():

    df = get_dataframe()

    df.to_csv(students_file, index=False)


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

        df = get_dataframe()

        print(df.to_string(index=False))


    # ====================================
    # OPTION 2: PERFORMANCE ANALYSIS
    # ====================================

    elif choice == "2":

        print("\nSTUDENT PERFORMANCE ANALYSIS")

        if not students:
            print("No student records available.")
            continue

        df = get_dataframe()

        total_marks = np.sum(df["Marks"].to_numpy())
        average = np.mean(df["Marks"].to_numpy())

        for _, student in df.iterrows():

            name = student["Name"]
            marks = student["Marks"]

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

        print("----------------------")
        print("Total Marks:", total_marks)
        print("Average Marks:", round(average, 2))

        print("\nPANDAS STATISTICAL SUMMARY")
        print(df[["Marks", "Attendance"]].describe())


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

        df = get_dataframe()

        plt.bar(df["Name"], df["Marks"])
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

        df = get_dataframe()

        pass_count = int(np.sum(df["Marks"].to_numpy() >= 40))
        fail_count = len(df) - pass_count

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

        df = get_dataframe()

        for _, student in df.iterrows():

            name = student["Name"]
            attendance = student["Attendance"]

            if attendance >= 75:
                status = "Good Attendance"
            else:
                status = "Low Attendance"

            print("----------------------")
            print("Name:", name)
            print("Attendance:", attendance, "%")
            print("Status:", status)

        average_attendance = np.mean(df["Attendance"].to_numpy())

        print("----------------------")
        print("Average Attendance:", round(average_attendance, 2), "%")


    # ====================================
    # OPTION 8: SEARCH STUDENT
    # ====================================

    elif choice == "8":

        print("\nSTUDENT SEARCH")

        search_name = input("Enter student name: ").strip()

        df = get_dataframe()

        result_df = df[
            df["Name"].str.lower() == search_name.lower()
        ]

        if not result_df.empty:

            student = result_df.iloc[0]

            name = student["Name"]
            marks = student["Marks"]
            attendance = student["Attendance"]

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

        else:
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

        df = get_dataframe()

        sorted_df = df.sort_values(
            by="Marks",
            ascending=False
        )

        print(sorted_df.to_string(index=False))


    # ====================================
    # OPTION 14: STUDENT RANKING
    # ====================================

    elif choice == "14":

        print("\nSTUDENT RANKING")

        if not students:
            print("No student records available.")
            continue

        df = get_dataframe()

        ranked_df = df.sort_values(
            by="Marks",
            ascending=False
        ).reset_index(drop=True)

        ranked_df.insert(
            0,
            "Rank",
            np.arange(1, len(ranked_df) + 1)
        )

        print(ranked_df.to_string(index=False))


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

        df = get_dataframe()

        report_df = df.sort_values(
            by="Marks",
            ascending=False
        ).reset_index(drop=True)

        report_df.insert(
            0,
            "Rank",
            np.arange(1, len(report_df) + 1)
        )

        report_df["Performance Category"] = np.where(
            report_df["Marks"] >= 80,
            "Excellent",
            np.where(
                report_df["Marks"] >= 60,
                "Good",
                "Needs Improvement"
            )
        )

        report_df["Result"] = np.where(
            report_df["Marks"] >= 40,
            "PASS",
            "FAIL"
        )

        report_df.to_csv(
            "student_performance_report.csv",
            index=False
        )

        print("\nStudent Performance Report Generated Successfully!")
        print("File Name: student_performance_report.csv")
        print("Total Students:", len(report_df))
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

        df = get_dataframe()

        sorted_df = df.sort_values(
            by="Marks",
            ascending=False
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

        average_marks = np.mean(df["Marks"].to_numpy())

        pass_count = int(np.sum(df["Marks"].to_numpy() >= 40))
        fail_count = len(df) - pass_count

        summary = Paragraph(
            "Total Students: " + str(len(df)) +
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

        for rank, (_, student) in enumerate(sorted_df.iterrows(), start=1):

            name = student["Name"]
            marks = student["Marks"]
            attendance = student["Attendance"]

            if marks >= 80:
                category = "Excellent"
            elif marks >= 60:
                category = "Good"
            else:
                category = "Needs Improvement"

            result = "PASS" if marks >= 40 else "FAIL"

            data.append([
                str(rank),
                str(name),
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
        print("Total Students:", len(df))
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

        df = get_dataframe()

        names = df["Name"].tolist()
        marks = df["Marks"].to_numpy()
        attendance = df["Attendance"].to_numpy()

        pass_count = int(np.sum(marks >= 40))
        fail_count = len(marks) - pass_count

        average_marks = np.mean(marks)
        average_attendance = np.mean(attendance)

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

        print("Total Students:", len(df))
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

        df = get_dataframe()

        topper_index = df["Marks"].idxmax()
        lowest_index = df["Marks"].idxmin()

        topper = df.loc[topper_index]
        lowest_performer = df.loc[lowest_index]

        difference = np.max(df["Marks"].to_numpy()) - np.min(
            df["Marks"].to_numpy()
        )

        print("\nCLASS TOPPER")
        print("----------------------")
        print("Name:", topper["Name"])
        print("Marks:", topper["Marks"])
        print("Attendance:", topper["Attendance"], "%")

        print("\nLOWEST PERFORMER")
        print("----------------------")
        print("Name:", lowest_performer["Name"])
        print("Marks:", lowest_performer["Marks"])
        print("Attendance:", lowest_performer["Attendance"], "%")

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

        df = get_dataframe()

        names = df["Name"].tolist()
        marks = df["Marks"].to_numpy()
        attendance = df["Attendance"].to_numpy()

        average_marks = np.mean(marks)

        topper_index = np.argmax(marks)
        topper = df.iloc[topper_index]

        categories = np.where(
            marks >= 80,
            "Excellent",
            np.where(
                marks >= 60,
                "Good",
                "Needs Improvement"
            )
        )

        category_counts = [
            np.sum(categories == "Excellent"),
            np.sum(categories == "Good"),
            np.sum(categories == "Needs Improvement")
        ]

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

        plt.bar(
            ["Excellent", "Good", "Needs Improvement"],
            category_counts
        )

        plt.title("Performance Categories")
        plt.ylabel("Number of Students")
        plt.xticks(rotation=20)

        plt.subplot(1, 3, 3)

        bar_colors = [
            "orange" if name == topper["Name"] else "steelblue"
            for name in names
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
        print("Class Topper:", topper["Name"])
        print("Topper Marks:", topper["Marks"])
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

        df = get_dataframe()

        total_students = len(df)

        marks = df["Marks"].to_numpy()
        attendance = df["Attendance"].to_numpy()

        total_marks = np.sum(marks)
        average_marks = np.mean(marks)

        average_attendance = np.mean(attendance)

        pass_count = int(np.sum(marks >= 40))
        fail_count = total_students - pass_count

        topper = df.loc[df["Marks"].idxmax()]
        lowest_performer = df.loc[df["Marks"].idxmin()]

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
        print("Topper Name:", topper["Name"])
        print("Topper Marks:", topper["Marks"])
        print("Topper Attendance:", topper["Attendance"], "%")

        print("\nLOWEST PERFORMER DETAILS")
        print("------------------------------------")
        print("Student Name:", lowest_performer["Name"])
        print("Student Marks:", lowest_performer["Marks"])
        print("Student Attendance:", lowest_performer["Attendance"], "%")

        print("\nOVERALL CLASS PERFORMANCE")
        print("------------------------------------")
        print("Class Performance:", overall_performance)

        print("\nNUMPY STATISTICAL ANALYSIS")
        print("------------------------------------")
        print("Maximum Marks:", np.max(marks))
        print("Minimum Marks:", np.min(marks))
        print("Standard Deviation:", round(np.std(marks), 2))

        print("\nPANDAS DATA SUMMARY")
        print("------------------------------------")
        print(df.describe())

        print("\n====================================")
        print(" PROJECT SUMMARY GENERATED SUCCESSFULLY!")
        print("====================================")


    # ====================================
    # INVALID CHOICE
    # ====================================

    else:
        print("Invalid choice! Please try again.")
