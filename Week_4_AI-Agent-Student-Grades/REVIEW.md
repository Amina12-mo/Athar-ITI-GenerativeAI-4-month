# Code Review

## Finding 1: Missing mark handling

**Issue:** The initial implementation converted each mark directly with `float(...)`. For an empty mark, this attempted `float('')`.

**Why it matters:** Converting an empty string to a float raises `ValueError`. Without handling that invalid record, the exception stops the application and prevents later students from being processed.

**How it was checked:** Running `python student_grades.py` against the supplied CSV produced a `ValueError` at the empty `midterm` value for Salma Mostafa (S006), after printing the preceding students. The application stopped before processing the remaining rows. Validation was subsequently added and checked with an in-memory CSV containing an empty mark; the student was reported and a following valid student was still processed.

## Finding 2: Missing input validation

**Issue:** The initial implementation converted marks to numbers but did not check whether they were within the valid 0–100 range.

**Why it matters:** A mark above 100 or below 0 could be included in the average and produce a result that does not represent a valid mark set.

**How it was checked:** After range validation was added, in-memory CSV tests supplied a mark of `105` and a mark of `-1`. Each test verified that the invalid student was reported and skipped, and that a following valid student was still processed. Both checks passed.

## Finding 3: Assumption about CSV structure

**Issue:** `read_students()` assumes every required column exists. It accesses each required field with `row[column]`.

**Why it matters:** If a required column is missing from the CSV header, looking it up in the row can raise `KeyError` and stop the application.

**How it was checked:** This potential issue was identified by inspecting `read_students()`. A CSV with a missing required column was not tested, so this is not a reported runtime failure.
