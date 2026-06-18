# Student Grade Calculator - Documentation

## 1. Introduction

The Student Grade Calculator is a Python-based application developed to manage student academic records efficiently. The program collects marks for multiple students, calculates averages, assigns grades, generates personalized feedback comments, and displays class statistics.

This project was developed as part of the Python Internship Week 2 assignment to practice control flow, data structures, functions, exception handling, and file handling concepts.

---

## 2. Project Objective

The primary objective of this project is to:

* Collect student information and marks.
* Calculate average marks.
* Assign grades automatically.
* Generate personalized comments.
* Display class statistics.
* Search student records.
* Save results to a text file.

---

## 3. Software Requirements

### Hardware Requirements

* Computer/Laptop
* Minimum 4 GB RAM

### Software Requirements

* Python 3.x
* Visual Studio Code (Optional)
* Command Prompt / Terminal

---

## 4. Program Workflow

1. Start the application.
2. Display the main menu.
3. Add student details.
4. Enter marks for three subjects.
5. Validate all inputs.
6. Calculate average marks.
7. Assign grades and comments.
8. Store records in a list of dictionaries.
9. View results and statistics.
10. Search for specific students.
11. Save results to a report file.
12. Exit the program.

---

## 5. Functional Modules

### Module 1: Add Student

Purpose:

* Collect student details.
* Accept marks for three subjects.
* Validate marks between 0 and 100.

Inputs:

* Student Name
* Math Marks
* Science Marks
* English Marks

Output:

* Student record stored successfully.

---

### Module 2: Grade Calculation

Purpose:

* Calculate grades based on average marks.

Grading Criteria:

| Average Marks | Grade |
| ------------- | ----- |
| 90 - 100      | A     |
| 80 - 89       | B     |
| 70 - 79       | C     |
| 60 - 69       | D     |
| Below 60      | F     |

---

### Module 3: Feedback Generation

Purpose:
Generate comments according to student performance.

Examples:

* A → Outstanding Performance
* B → Very Good Work
* C → Good Effort
* D → Needs More Practice
* F → Must Improve Significantly

---

### Module 4: View Results

Displays:

* Student Name
* Subject Marks
* Average Marks
* Grade
* Feedback Comment

---

### Module 5: Class Statistics

Calculates:

* Total Students
* Class Average
* Highest Score
* Lowest Score
* Pass Percentage
* Grade Distribution

---

### Module 6: Student Search

Purpose:
Search for a student using their name.

Output:

* Student details if found.
* Error message if not found.

---

### Module 7: Save Results

Purpose:
Save all student records and statistics into a text file.

Generated File:

student_report.txt

---

## 6. Data Structures Used

### Lists

Used for:

* Storing subject marks.
* Storing student records.

Example:

```python
marks = [85, 90, 88]
```

### Dictionaries

Used for:

* Storing complete student information.

Example:

```python
student = {
    "name": "Rahul",
    "marks": [85, 90, 88],
    "average": 87.67,
    "grade": "B"
}
```

---

## 7. Error Handling

The program uses try-except blocks to handle invalid inputs.

Examples:

* Non-numeric marks
* Invalid menu choices
* Marks outside 0–100 range
* Empty student names

---

## 8. Testing

### Test Case 1

Input:

Name: Vaibhavi

Marks: 95, 96, 94

Expected Grade: A

Result: Pass

### Test Case 2

Input:

Name: Rahul

Marks: 82, 85, 80

Expected Grade: B

Result: Pass

### Test Case 3

Input:

Marks: 120

Expected Result:

Display validation error.

Result: Pass

---

## 9. Learning Outcomes

Through this project, the following concepts were learned:

* Functions
* Lists
* Dictionaries
* Loops
* Conditional Statements
* Exception Handling
* File Handling
* Data Validation
* Menu Driven Programming
* Statistical Calculations

---

## 10. Future Enhancements

* Store records permanently using JSON.
* Export reports to CSV.
* Add graphical user interface (GUI).
* Add subject-wise analysis.
* Generate charts and reports.

---

## 11. Conclusion

The Student Grade Calculator successfully automates student grade management by calculating averages, assigning grades, generating comments, displaying statistics, and saving reports. The project demonstrates practical implementation of Python programming fundamentals and problem-solving techniques.

---

## Author

Vaibhavi BH

Python Internship - Week 2
