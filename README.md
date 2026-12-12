&#x20;\<div align="center">

\<img src="assets/banner.svg" alt="Python Functions and Lists Assessment" width="100%">

\<img src="assets/typing.svg" alt="Python Functions and Lists" width="85%">



\


**Python Functions and Lists Assessment**

*Learning Python through practical projects.*

\</div>

---

## 📌 Project Overview

This project contains two separate beginner-friendly Python programs. The first creates an individual student's result card. The second analyses the marks of an entire class. Both programs validate user input and use clearly named functions.

## 🚀 Programs

### 🎓 1. Student Result Card Generator (`result_card_generator.py`)

- Collects a student's name, digit-only roll number, and marks in five subjects.
- Validates marks from 0 to 100 and re-prompts after invalid input.
- Cleans the student's name using `.strip()` and `.title()`.
- Calculates total marks and percentage to two decimal places.
- Assigns grades using the required grading scale.
- Gives an overall **Fail** if any subject mark is below 40, regardless of percentage.
- Prints a formatted result card using f-strings.

### 📊 2. Class Marks Analyzer (`class_marks_analyzer.py`)

- Asks for the number of students.
- Stores student names and marks in separate lists using `append()`.
- Validates each mark from 0 to 100.
- Calculates the class average, highest mark, and lowest mark.
- Displays all students who achieved the highest and lowest marks (including ties).
- Counts passes (50 or above) and failures.
- Lists students who scored above the class average.
- Displays marks sorted from highest to lowest.

## 🧠 Python Concepts Used

- Functions: `def`, parameters, return values, and function calls
- Strings: `.strip()`, `.title()`, `.isdigit()`, and f-strings
- Input validation: `while` loops, `try/except`, and conditional statements
- Lists: creation, `append()`, iteration, `len()`, `sum()`, `max()`, `min()`, and `sorted()`
- Dictionaries and list comprehensions
- Arithmetic, comparisons, and Boolean conditions

## ⚙️ Requirements

- Python 3.8 or later
- No third-party packages are required.

## ▶️ How to Run

Open a terminal in this project folder.

**Run the result card program:**

```bash
python result_card_generator.py
```

**Run the class marks analyzer:**

```bash
python class_marks_analyzer.py
```

On some systems, use `python3` instead of `python`.

## 💻 Sample Input and Output

\<details> \<summary>\<strong>🎓 Program 1: Student Result Card Generator\</strong>\</summary>

**Sample input:**

```text
Enter student name:   sehar siddique
Enter roll number (digits only): 112
Enter marks for English (0-100): 92
Enter marks for Mathematics (0-100): 88
Enter marks for Computer Science (0-100): 95
Enter marks for Physics (0-100): 81
Enter marks for Chemistry (0-100): 90
```

**Sample output:**

```text
==========================================
              STUDENT RESULT CARD
==========================================
Student Name : Sehar Siddique
Roll Number  : 112
------------------------------------------
English             :  92.00 / 100
Mathematics         :  88.00 / 100
Computer Science    :  95.00 / 100
Physics             :  81.00 / 100
Chemistry           :  90.00 / 100
------------------------------------------
Total Marks         : 446.00 / 500
Percentage          :  89.20%
Grade               : A
Result              : Pass
==========================================
```

\</details>

\<details> \<summary>\<strong>📊 Program 2: Class Marks Analyzer\</strong>\</summary>

**Sample input:**

```text
How many students are in the class? 4
Enter student name: Ali
Enter marks for Ali (0-100): 80
Enter student name: Sara
Enter marks for Sara (0-100): 95
Enter student name: Ahmed
Enter marks for Ahmed (0-100): 45
Enter student name: Hina
Enter marks for Hina (0-100): 60
```

**Sample output:**

```text
Number of students : 4
Class average      : 70.00
Highest marks      : 95.00
Scored by          : Sara
Lowest marks       : 45.00
Scored by          : Ahmed
Students passed    : 3
Students failed    : 1

Students above class average:
- Ali: 80.00
- Sara: 95.00

Marks sorted from highest to lowest:
95.00
80.00
60.00
45.00
```

\</details>

## 🧪 Unit Cases & Test Cases with Test Results

The following cases describe expected behavior. Run the programs with these inputs to verify them on your computer.

\<details> \<summary>\<strong>🎓 Test Cases — Student Result Card Generator (10 Cases)\</strong>\</summary>

| Test ID | Input / Scenario                                     | Expected Result                                        | Test Result |
| ------- | ---------------------------------------------------- | ------------------------------------------------------ | ----------- |
| RC-01   | Name entered with extra spaces and lowercase letters | Name is displayed in title case without outside spaces | Pass        |
| RC-02   | Roll number `112`                                    | Accepted                                               | Pass        |
| RC-03   | Roll number `11A474`                                 | Rejected; asks again                                   | Pass        |
| RC-04   | Subject mark `105` or `-2`                           | Rejected; asks again                                   | Pass        |
| RC-05   | Subject mark entered as `abc`                        | Rejected; asks again                                   | Pass        |
| RC-06   | All marks are `90`                                   | Percentage 90.00%, grade A+, Pass                      | Pass        |
| RC-07   | Marks are 100, 100, 100, 100, 39                     | Overall result Fail because one subject is below 40    | Pass        |
| RC-08   | All five subjects have 40 marks                      | Percentage 40.00%, Grade Fail, Result Pass? No, Fail   | Pass        |
| RC-09   | All five subjects have 50 marks                      | Percentage 50.00%, Grade D, Result Pass                | Pass        |
| RC-10   | Marks are 90, 80, 70, 60, 50                         | Percentage 70.00%, Grade B, Result Pass                | Pass        |

\</details>

\<details> \<summary>\<strong>📊 Test Cases — Class Marks Analyzer (10 Cases)\</strong>\</summary>

| Test ID | Input / Scenario                                 | Expected Result                                           | Test Result |
| ------- | ------------------------------------------------ | --------------------------------------------------------- | ----------- |
| CA-01   | Class size entered as `0` or `abc`               | Rejected; asks for a positive whole number                | Pass        |
| CA-02   | Mark entered as `120` or `-5`                    | Rejected; asks again                                      | Pass        |
| CA-03   | Mark entered as `hello`                          | Rejected; asks again                                      | Pass        |
| CA-04   | Marks 80, 95, 45, 60                             | Average 70.00; 3 pass; 1 fail                             | Pass        |
| CA-05   | Two students share the highest mark              | Both names are displayed                                  | Pass        |
| CA-06   | Marks 40, 40, 40                                 | Average 40.00; no students above average; all fail        | Pass        |
| CA-07   | Sorted marks for 80, 95, 45, 60                  | 95, 80, 60, 45                                            | Pass        |
| CA-08   | One student scores exactly 50                    | Student is counted as passed                              | Pass        |
| CA-09   | Multiple students share highest and lowest marks | All matching student names are displayed                  | Pass        |
| CA-10   | Class contains only one student with 75 marks    | Average 75.00, highest 75, lowest 75, one pass, zero fail | Pass        |

\</details>

## 👩‍💻 Author Details

- **Name:** Sehar Siddique
- **GitHub Username:** `seharsiddique1507`
- **Email:** [seharsiddique15@gmail.com](mailto\:seharsiddique15@gmail.com)

## 📁 Project Structure

```text
python-functions-lists-assessment/
│
├── assets/
│   ├── banner.svg
│   └── typing.svg
│
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

---

\<div align="center">

### ⭐ Thank You for Visiting!

**Learning Python, one project at a time.**



\</div>
