
# STUDENT GRADE ANALYZER
# A Python-based student performance analysis system


SUBJECTS = ["Python", "Maths", "English", "Science", "Social"]
MAX_MARKS = 100
PASS_MARK = 35


def get_valid_integer(prompt, minimum=None, maximum=None):
    """Get and validate an integer input from the user."""

    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter a value less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a valid whole number.")


def get_student_marks():
    """Collect marks for all subjects."""

    marks = []

    for subject in SUBJECTS:
        mark = get_valid_integer(
            f"Enter {subject} marks (0-{MAX_MARKS}): ",
            0,
            MAX_MARKS
        )
        marks.append(mark)

    return marks


def calculate_grade(average):
    """Calculate the student's grade based on average marks."""

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_performance(marks):
    """Calculate total, average, grade and pass/fail status."""

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)

    result = (
        "PASS"
        if all(mark >= PASS_MARK for mark in marks)
        else "FAIL"
    )

    return {
        "total": total,
        "average": average,
        "grade": grade,
        "result": result
    }


def collect_student_details(student_number):
    """Collect and analyze one student's information."""

    print(f"\n--- Student {student_number} Details ---")

    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    marks = get_student_marks()
    performance = analyze_performance(marks)

    student = {
        "name": name,
        "marks": marks,
        "total": performance["total"],
        "average": performance["average"],
        "grade": performance["grade"],
        "result": performance["result"]
    }

    return student


def display_student_report(student):
    """Display the complete performance report of a student."""

    print("\n" + "=" * 40)
    print("           STUDENT REPORT")
    print("=" * 40)

    print(f"Student Name : {student['name']}")

    print("\nSubject-wise Marks:")
    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"{subject:<15}: {mark}/{MAX_MARKS}")

    print("-" * 40)
    print(f"Total Marks  : {student['total']}/{len(SUBJECTS) * MAX_MARKS}")
    print(f"Average      : {student['average']:.2f}%")
    print(f"Grade        : {student['grade']}")
    print(f"Final Result : {student['result']}")
    print("=" * 40)


def display_class_summary(students):
    """Display a summary of all students."""

    print("\n" + "=" * 65)
    print("                  CLASS PERFORMANCE SUMMARY")
    print("=" * 65)

    print(f"{'Name':<20}{'Total':<12}{'Average':<12}{'Grade':<10}{'Result'}")
    print("-" * 65)

    for student in students:
        print(
            f"{student['name']:<20}"
            f"{student['total']:<12}"
            f"{student['average']:<12.2f}"
            f"{student['grade']:<10}"
            f"{student['result']}"
        )

    passed = sum(1 for student in students if student["result"] == "PASS")
    failed = len(students) - passed

    print("-" * 65)
    print(f"Total Students : {len(students)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print("=" * 65)


def main():
    """Main function to run the Student Grade Analyzer."""

    print("\n" + "=" * 40)
    print("       STUDENT GRADE ANALYZER")
    print("=" * 40)

    number_of_students = get_valid_integer(
        "Enter number of students: ", 1
    )

    students = []

    for student_number in range(1, number_of_students + 1):
        student = collect_student_details(student_number)
        students.append(student)

    print("\n\nINDIVIDUAL STUDENT REPORTS")

    for student in students:
        display_student_report(student)

    display_class_summary(students)

    print("\nStudent Grade Analysis Completed Successfully!")


if __name__ == "__main__":
    main()

