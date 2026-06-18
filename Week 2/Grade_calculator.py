# ==========================================================
# Name: Vaibhavi BH
# Project: Student Grade Calculator
# Week 2 Internship Project
#
# Description:
# This program allows users to enter marks for multiple
# students, calculates averages, assigns grades,
# generates feedback comments, displays statistics,
# searches student records, and saves results to a file.
#
# Concepts Used:
# - Functions
# - Lists and Dictionaries
# - Loops (for, while)
# - Conditional Statements
# - Exception Handling
# - File Handling
# - String Formatting
# ==========================================================

# List to store all student records
students = []

from datetime import datetime
# Function to calculate grade based on average marks
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Function to provide feedback based on grade
def get_comment(grade):
    comments = {
        "A": "Outstanding Performance",
        "B": "Very Good Work",
        "C": "Good Effort",
        "D": "Needs More Practice",
        "F": "Must Improve Significantly"
    }
    return comments[grade]


# Function to get validated marks
def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter numeric values.")


# Function to add student details
def add_student():
    print("\n----- Add Student -----")

    while True:
        name = input("Enter Student Name: ").strip()

        if name:
            break

        print("Student name cannot be empty.")

    # Collect marks for three subjects
    math = get_valid_marks("Math")
    science = get_valid_marks("Science")
    english = get_valid_marks("English")

    # Store marks in a list
    marks = [math, science, english]

    # Calculate average marks
    average = sum(marks) / len(marks)

    # Determine grade and feedback
    grade = calculate_grade(average)
    comment = get_comment(grade)

    # Store all student information in dictionary format
    student = {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade,
        "comment": comment
    }

    students.append(student)

    print(f"\n{name}'s record added successfully.")


# Function to display all student records
def view_results():

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 90)
    print(f"STUDENT RESULTS ({len(students)} Students)")   
    print("=" * 90)

    print(
        f"{'Name':<15}"
        f"{'Math':>8}"
        f"{'Science':>10}"
        f"{'English':>10}"
        f"{'Average':>10}"
        f"{'Grade':>8}"
        f"{'Comment':>25}"
    )

    print("-" * 90)

    for student in students:

        print(
            f"{student['name']:<15}"
            f"{student['marks'][0]:>8.1f}"
            f"{student['marks'][1]:>10.1f}"
            f"{student['marks'][2]:>10.1f}"
            f"{student['average']:>10.2f}"
            f"{student['grade']:>8}"
            f"{student['comment']:>25}"
        )


# Function to calculate and display class statistics
def class_statistics():

    if not students:
        print("\nNo student data available.")
        return

    averages = [student["average"] for student in students]

    class_average = sum(averages) / len(averages)
    highest = max(averages)
    lowest = min(averages)

    highest_student = next(
        student["name"]
        for student in students
        if student["average"] == highest
    )

    lowest_student = next(
        student["name"]
        for student in students
        if student["average"] == lowest
    )

    passed_students = sum(
        1 for student in students
        if student["grade"] != "F"
    )

    pass_percentage = (
        passed_students / len(students)
    ) * 100

    # Count students in each grade category
    a_count = sum(1 for student in students if student["grade"] == "A")
    b_count = sum(1 for student in students if student["grade"] == "B")
    c_count = sum(1 for student in students if student["grade"] == "C")
    d_count = sum(1 for student in students if student["grade"] == "D")
    f_count = sum(1 for student in students if student["grade"] == "F")

    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students : {len(students)}")
    print(f"Class Average  : {class_average:.2f}")
    print(f"Highest Score  : {highest:.2f} ({highest_student})")
    print(f"Lowest Score   : {lowest:.2f} ({lowest_student})")
    print(f"Pass Percentage: {pass_percentage:.2f}%")

    print("=" * 50)


# Function to search for a student
def search_student():

    if not students:
        print("\nNo student records available.")
        return

    search_name = input(
        "\nEnter student name to search: "
    ).strip().lower()

    found = False

    for student in students:

        if student["name"].lower() == search_name:

            print("\nStudent Found")
            print("-" * 30)

            print(f"Name    : {student['name']}")
            print(f"Math    : {student['marks'][0]}")
            print(f"Science : {student['marks'][1]}")
            print(f"English : {student['marks'][2]}")        
            print(f"Average : {student['average']:.2f}")
            print(f"Grade   : {student['grade']}")
            print(f"Comment : {student['comment']}")

            found = True
            break

    if not found:
        print("Student not found.")


# Function to save results to a text file
def save_results():

    if not students:
        print("\nNo student data available.")
        return

    try:

        with open("student_report.txt", "w") as file:

            file.write("STUDENT GRADE REPORT\n")
            file.write("=" * 60 + "\n\n")
            file.write(
                f"Generated On: "
                f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n"
            )

            for student in students:

                file.write(
                    f"Name    : {student['name']}\n"
                )

                file.write(
                    f"Marks   : {student['marks']}\n"
                )

                file.write(
                    f"Average : {student['average']:.2f}\n"
                )

                file.write(
                    f"Grade   : {student['grade']}\n"
                )

                file.write(
                    f"Comment : {student['comment']}\n"
                )

                file.write("-" * 60 + "\n")

        print(
            "\nResults successfully saved "
            "to student_report.txt"
        )

    except Exception as error:
        print(f"Error saving file: {error}")


# Main menu function
def main():

    while True:

        print("\n" + "=" * 50)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 50)

        print("1. Add Student")
        print("2. View Results")
        print("3. Class Statistics")
        print("4. Search Student")
        print("5. Save Results")
        print("6. Exit")

        choice = input(
            "\nEnter your choice (1-6): "
        ).strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_results()

        elif choice == "3":
            class_statistics()

        elif choice == "4":
            search_student()

        elif choice == "5":
            save_results()

        elif choice == "6":
            print(
                "\nThank you for using "
                "Student Grade Calculator."
            )
            break

        else:
            print(
                "Invalid choice. "
                "Please select between 1 and 6."
            )


# Program execution starts here
if __name__ == "__main__":
    main()
