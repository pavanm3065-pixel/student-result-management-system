# Student Result Management System

A beginner-friendly Python project that collects student details and subject marks, calculates the total and percentage, checks pass/fail status, and assigns a grade.

## Features

- Collects the student's first name, last name, and student ID.
- Accepts marks for English, Maths, Science, Physics, and Biology.
- Validates that each subject mark is between 0 and 100.
- Calculates total marks and percentage.
- Declares **PASS** only when every subject mark is at least 35.
- Assigns a grade based on the overall percentage when the student passes.

## Grading System

| Percentage | Grade |
|---|---|
| 90–100% | A+ |
| 80–below 90% | A |
| 70–below 80% | B |
| 60–below 70% | C |
| 50–below 60% | D |
| Below 50% | F |

If a student scores below 35 in any subject, the result is **FAIL** and the grade is **F**.

## Requirements

- Python 3
- No third-party libraries required

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python student_result_management_system.py
```

On Windows, you can also use:

```bash
py student_result_management_system.py
```

## Concepts Practised

- `input()` and `print()`
- Variables and data types
- Type conversion with `float()`
- String methods: `.strip()` and `.title()`
- Arithmetic operations
- `if`, `elif`, and `else`
- Logical operator: `and`
- Chained comparisons
- f-strings

## Current Limitations

- Non-numeric input for marks is not handled yet.
- The program processes one student's result per run.
- Results are not saved to a file or database.

## Project Status

Beginner Python learning project.
