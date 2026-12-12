
# Class Marks Analyzer
# This program analyses marks entered for all students in a class.


def get_positive_integer(prompt):
    # Gets a whole number greater than zero and re-asks after invalid input.
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Please enter a whole number greater than zero.")


def get_valid_mark(name):
    # Gets one student's mark and validates that it is between 0 and 100.
    while True:
        value = input(f"Enter marks for {name} (0-100): ").strip()
        try:
            mark = float(value)
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_above_average_students(names, marks, average):
    # Returns the names and marks of students scoring above the class average.
    return [(names[i], marks[i]) for i in range(len(marks)) if marks[i] > average]


def display_analysis(names, marks):
    # Calculates and displays the class performance summary.
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    passed = sum(1 for mark in marks if mark >= 50)
    failed = len(marks) - passed

    print("\n" + "=" * 48)
    print("                 CLASS MARKS ANALYSIS")
    print("=" * 48)
    print(f"Number of students : {len(names)}")
    print(f"Class average      : {average:.2f}")
    print(f"Highest marks      : {highest:.2f}")
    print("Scored by          : " + ", ".join(
        names[i] for i in range(len(marks)) if marks[i] == highest
    ))
    print(f"Lowest marks       : {lowest:.2f}")
    print("Scored by          : " + ", ".join(
        names[i] for i in range(len(marks)) if marks[i] == lowest
    ))
    print(f"Students passed    : {passed}")
    print(f"Students failed    : {failed}")

    above_average = get_above_average_students(names, marks, average)
    print("\nStudents above class average:")
    if above_average:
        for student_name, student_mark in above_average:
            print(f"- {student_name}: {student_mark:.2f}")
    else:
        print("No students scored above the class average.")

    print("\nMarks sorted from highest to lowest:")
    for mark in sorted(marks, reverse=True):
        print(f"{mark:.2f}")

    print("=" * 48)


def main():
    # Collects student names and marks, then starts the class analysis.
    print("\n========== CLASS MARKS ANALYZER ==========")
    student_count = get_positive_integer("How many students are in the class? ")

    names = []
    marks = []

    for student_number in range(1, student_count + 1):
        print(f"\nStudent {student_number}")
        name = input("Enter student name: ").strip().title()
        while not name:
            print("Name cannot be empty.")
            name = input("Enter student name: ").strip().title()

        mark = get_valid_mark(name)
        names.append(name)
        marks.append(mark)

    display_analysis(names, marks)


if __name__ == "__main__":
    main()
