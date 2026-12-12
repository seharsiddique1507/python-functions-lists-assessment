
# Student Result Card Generator
# This program collects one student's details and prints a result card.

SUBJECTS = ["English", "Mathematics", "Computer Science", "Physics", "Chemistry"]


def format_name(name):
    # Removes extra spaces and capitalizes each word in the student's name.
    return name.strip().title()


def get_valid_marks(subject):
    # Gets marks for one subject and repeats until the value is between 0 and 100.
    while True:
        marks_input = input(f"Enter marks for {subject} (0-100): ").strip()

        try:
            marks = float(marks_input)
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_percentage(total, max_total):
    # Calculates the percentage from the obtained and maximum marks.
    return (total / max_total) * 100


def get_grade(percentage):
    # Returns the grade that matches the student's percentage.
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "Fail"


def get_valid_roll_number():
    # Accepts a roll number only when it contains digits.
    while True:
        roll_number = input("Enter roll number (digits only): ").strip()
        if roll_number.isdigit():
            return roll_number
        print("Invalid roll number. Use digits only (for example, 112474).")


def main():
    # Collects student information, calculates the result, and displays the card.
    print("\n===== STUDENT RESULT CARD GENERATOR =====")
    name = format_name(input("Enter student name: "))
    while not name:
        print("Name cannot be empty.")
        name = format_name(input("Enter student name: "))

    roll_number = get_valid_roll_number()

    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_valid_marks(subject)

    total = sum(marks.values())
    max_total = len(SUBJECTS) * 100
    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)

    # A student fails if any individual subject mark is below 40.
    if any(mark < 40 for mark in marks.values()):
        status = "Fail"
        grade = "Fail"
    else:
        status = "Pass"

    print("\n" + "=" * 42)
    print("              STUDENT RESULT CARD")
    print("=" * 42)
    print(f"Student Name : {name}")
    print(f"Roll Number  : {roll_number}")
    print("-" * 42)
    for subject, mark in marks.items():
        print(f"{subject:<20}: {mark:>6.2f} / 100")
    print("-" * 42)
    print(f"{'Total Marks':<20}: {total:>6.2f} / {max_total}")
    print(f"{'Percentage':<20}: {percentage:>6.2f}%")
    print(f"{'Grade':<20}: {grade}")
    print(f"{'Result':<20}: {status}")
    print("=" * 42)


if __name__ == "__main__":
    main()
