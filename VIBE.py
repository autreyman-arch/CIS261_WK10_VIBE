# Matthew Autrey
# CIS261
# WK10 VIBE Coding

import math
import os


DATA_FILE = "student_grades.txt"


class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_grade(self):
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"

    def to_file_string(self):
        return (
            f"{self.name}|{self.student_id}|{self.test1:.2f}|"
            f"{self.test2:.2f}|{self.test3:.2f}|"
            f"{self.average:.2f}|{self.grade}"
        )


def load_students():
    students = []

    if not os.path.exists(DATA_FILE):
        return students

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue

                data = line.rstrip("\n").split("|")
                if len(data) != 7 or not data[0].strip() or not data[1].strip():
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                try:
                    scores = [float(data[index]) for index in (2, 3, 4)]
                    if any(
                        not math.isfinite(score) or score < 0 or score > 100
                        for score in scores
                    ):
                        raise ValueError("score is outside 0-100")
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                # Average and grade are recalculated to keep loaded records consistent.
                students.append(Student(data[0], data[1], *scores))
    except (OSError, UnicodeError) as error:
        print(f"Error loading {DATA_FILE}: {error}")

    return students


def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student in students:
                file.write(student.to_file_string() + "\n")
    except OSError as error:
        print(f"Error saving {DATA_FILE}: {error}")
        return False

    print("\nRecords saved successfully.")
    return True


def get_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if math.isfinite(score) and 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid score. Please enter a numeric value.")


def add_student(students):
    print("\nADD STUDENT")
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name or not student_id or "|" in name or "|" in student_id:
        print("Name and ID are required and cannot contain '|'.")
        return

    test1 = get_score("Enter Test 1 score (0-100): ")
    test2 = get_score("Enter Test 2 score (0-100): ")
    test3 = get_score("Enter Test 3 score (0-100): ")

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print("\nStudent added successfully.")
    print(f"Average Score: {student.average:.2f}")
    print(f"Letter Grade : {student.grade}")


def display_students(students):
    if not students:
        print("\nNo student records found.")
        return

    print("\nSTUDENT RECORDS")
    print("-" * 105)
    print(
        f"{'Name':<25}{'ID':<15}{'Test 1':>10}{'Test 2':>10}"
        f"{'Test 3':>10}{'Average':>12}{'Grade':>8}"
    )
    print("-" * 105)

    for student in students:
        print(
            f"{student.name:<25}{student.student_id:<15}"
            f"{student.test1:>10.2f}{student.test2:>10.2f}"
            f"{student.test3:>10.2f}{student.average:>12.2f}"
            f"{student.grade:>8}"
        )


def class_statistics(students):
    if not students:
        print("\nNo student records available.")
        return

    averages = [student.average for student in students]
    print("\nCLASS STATISTICS")
    print(f"Highest Average: {max(averages):.2f}")
    print(f"Lowest Average : {min(averages):.2f}")
    print(f"Class Average  : {sum(averages) / len(averages):.2f}")


def search_student(students):
    if not students:
        print("\nNo student records available.")
        return

    name_search = input("\nEnter student name to search: ").strip().casefold()
    matches = [
        student for student in students
        if student.name.casefold() == name_search
    ]

    if not matches:
        print("Student not found.")
        return

    for student in matches:
        print("\nSTUDENT FOUND")
        print(f"Name: {student.name}")
        print(f"ID: {student.student_id}")
        print(f"Test 1: {student.test1:.2f}")
        print(f"Test 2: {student.test2:.2f}")
        print(f"Test 3: {student.test3:.2f}")
        print(f"Average: {student.average:.2f}")
        print(f"Grade: {student.grade}")


def display_menu():
    print("\nSTUDENT GRADE CALCULATOR")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Class Statistics")
    print("4. Search Student")
    print("5. Save and Exit")
    print("Type ESC to save and exit")


def main():
    students = load_students()

    while True:
        display_menu()
        choice = input("Select an option: ").strip().upper()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice in ("5", "ESC"):
            if save_students(students):
                print("Program terminated.")
                break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
