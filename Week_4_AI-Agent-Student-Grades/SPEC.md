# Student Grades Calculator - SPEC.md

## Purpose

Create a simple Python application that reads a CSV file containing fictional student records, calculates each student’s average, and assigns a letter grade.

## Environment

- Python 3.11
- Standard library only
- Keep the Python script under 100 lines
- Synthetic data only
- No external dependencies

## Input

The application reads a CSV file with 5–10 fictional students.

Required columns:

- `student_id`
- `name`
- `quiz`
- `midterm`
- `assignment`
- `final`

Example valid record:

```csv
S001,Ahmed Hassan,92,88,95,90
```

## Grade Calculation

For each valid student record:

1. Read the four marks:
   - `quiz`
   - `midterm`
   - `assignment`
   - `final`
2. Calculate the arithmetic average:

```text
average = (quiz + midterm + assignment + final) / 4
```

3. Assign a letter grade:

| Average | Letter Grade |
|---|---|
| 90–100 | A |
| 80–less than 90 | B |
| 70–less than 80 | C |
| 60–less than 70 | D |
| Below 60 | F |

Do not use weighted grading.

## Output

For each valid student, print:

```text
Name: <name>, Average: <average>, Grade: <letter grade>
```

For example:

```text
Name: Ahmed Hassan, Average: 91.25, Grade: A
```

The average should be displayed with two decimal places.

## Edge Cases

### Empty CSV

If the CSV contains no student records:

```text
No student records found.
```

### Missing Mark

If a mark is missing or cannot be parsed as a number:

- Report the invalid record.
- Skip that student's grade calculation.

Example message:

```text
Invalid record for student: Mona Ali (S002) - missing or invalid mark.
```

### Mark Above 100

If any mark is greater than 100:

- Report the invalid record.
- Skip that student's grade calculation.

Example message:

```text
Invalid record for student: Laila Samir (S008) - mark above 100.
```

Marks below zero are also invalid. Report them as invalid marks.

## Restrictions

Do not add:

- Weighted grades
- Ranking
- Additional statistics
- Databases
- Web interfaces
- External packages
- Features unrelated to the requested calculation

## Required Checks

The application must demonstrate all five of the following checks:

1. **Normal A calculation**
   - Use marks: 92, 88, 95, and 90.
   - The average must be `91.25`.
   - The letter grade must be `A`.

2. **Boundary grades**
   - Verify that averages of 90, 80, 70, 60, and 59 produce grades:
     - `A`
     - `B`
     - `C`
     - `D`
     - `F`

3. **Missing mark**
   - Use a record with an empty `midterm` value.
   - Verify that the invalid record is reported.
   - Verify that the record is skipped.

4. **Mark above 100**
   - Use a record containing a mark of `105`.
   - Verify that the invalid record is reported.
   - Verify that the record is skipped.

5. **Empty CSV**
   - Use a CSV containing only headers.
   - Verify that `No student records found.` is displayed.
