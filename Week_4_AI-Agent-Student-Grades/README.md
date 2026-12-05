# Student Grades Calculator

Reads student marks from a CSV file, calculates the arithmetic average of four assessments, and assigns a letter grade.

## Features

- Read student marks from CSV.
- Calculate arithmetic averages for quiz, midterm, assignment, and final marks.
- Assign grades: A (90–100), B (80–<90), C (70–<80), D (60–<70), and F (<60).
- Validate marks against the 0–100 range.
- Report records with missing or invalid marks and skip their grade calculation.
- Print a message when the CSV contains no student records.

## Requirements

- Python 3.11
- Python standard library only; no third-party packages are required.

## Project structure

```text
.
├── .github/
│   └── copilot-instructions.md
├── marks.csv
├── README.md
├── REVIEW.md
├── SPEC.md
└── student_grades.py
```

## CSV input format

`marks.csv` must include these columns:

```csv
student_id,name,quiz,midterm,assignment,final
S001,Ahmed Hassan,92,88,95,90
```

## Installation and execution

Install Python 3.11 if it is not already available. From the project root, run:

```bash
python student_grades.py
```

## Example output

```text
Name: Ahmed Hassan, Average: 91.25, Grade: A
Invalid record for student: Salma Mostafa (S006) - missing or invalid mark.
Name: Karim Adel, Average: 83.75, Grade: B
Invalid record for student: Laila Samir (S008) - mark above 100.
```

Invalid records are reported with the student's name and ID, skipped, and do not prevent later records from being processed.
