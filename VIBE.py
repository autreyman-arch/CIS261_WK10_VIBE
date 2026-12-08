#Matthew Autrey
#CIS261
#WK10 VIBE Coding

import os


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
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"

    def to_file_string(self):
        return (f"{self.name}|{self.student_id}|{self.test1}|"
                f"{self.test2}|{self.test3}|"
                f"{self.average:.2f}|{self.grade}")


def load_students():
    students = []

    try:
        if os.path.exists("student_grades.txt"):
            with open("student_grades.txt", "r") as file:
                for line in file:
                    data = line.strip().split("|")

                    if len(data) == 7:
                        student = Student(
                            data[0],
                            data[1],
                            float(data[2]),
                            float(data[3]),
                            float(data[4])
                        )
                        students.append(student)

    except Exception as e:
        print("Error loading file:", e)

    return students


def save_students(students):
    try:
        with open("student_grades.txt", "w") as file:
            for student in students:
                file.write(student.to_file_string() + "\n")

        print("\nRecords saved successfully.")

    except Exception as e:
        print("Error saving file:", e)


def add_student(students):
    print("\nADD STUDENT")

    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    try:
        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))

        student = Student(name, student_id, test1, test2, test3)
        students.append(student)

        print("\nStudent added successfully.")
        print(f"Average Score: {student.average:.2f}")
        print(f"Letter Grade : {student.grade}")

    except ValueError:
        print("Invalid score. Please enter numeric values.")


def display_students(students):
    if len(students) == 0:
        print("\nNo student records found.")
        return

    print("\nSTUDENT RECORDS")
    print("-" * 105)

    print(f"{'Name':<25}"
      f"{'ID':<15}"
      f"{'Test 1':>10}"
      f"{'Test 2':>10}"
      f"{'Test 3':>10}"
      f"{'Average':>12}"
      f"{'Grade':>8}")

    print("-" * 105)

    for student in students:
        print(f"{student.name:<25}"
              f"{student.student_id:<15}"
              f"{student.test1:>10.2f}"
              f"{student.test2:>10.2f}"
              f"{student.test3:>10.2f}"
              f"{student.average:>12.2f}"
              f"{student.grade:>8}")


def class_statistics(students):
    if len(students) == 0:
        print("\nNo student records available.")
        return

    averages = [student.average for student in students]

    highest = max(averages)
    lowest = min(averages)
    class_avg = sum(averages) / len(averages)

    print("\nCLASS STATISTICS")
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average : {lowest:.2f}")
    print(f"Class Average  : {class_avg:.2f}")


def search_student(students):
    if len(students) == 0:
        print("\nNo student records available.")
        return

    name_search = input("\nEnter student name to search: ").lower()

    found = False

    for student in students:
        if student.name.lower() == name_search:
            print("\nSTUDENT FOUND")
            print(f"Name: {student.name}")
            print(f"ID: {student.student_id}")
            print(f"Test 1: {student.test1:.2f}")
            print(f"Test 2: {student.test2:.2f}")
            print(f"Test 3: {student.test3:.2f}")
            print(f"Average: {student.average:.2f}")
            print(f"Grade: {student.grade}")

            found = True

    if not found:
        print("Student not found.")


def display_menu():
    print("\nSTUDENT GRADE CALCULATOR")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Class Statistics")
    print("4. Search Student")
    print("5. Save and Exit")
    print("ESC, Exit Without Saving")


def main():
    students = load_students()

    while True:
        display_menu()

        choice = input("Select an option: ").upper()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            class_statistics(students)

        elif choice == "4":
            search_student(students)

        elif choice == "5":
            save_students(students)
            print("\nRecords saved successfully.")
            print("Program terminated.")
            break

        elif choice == "ESC":
            print("\nExiting without saving.")
            print("Program terminated.")
            break

        else:
            print("Invalid option. Try again.")


main()