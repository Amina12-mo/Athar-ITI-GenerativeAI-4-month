import csv


def read_students():
    columns = ("student_id", "name", "quiz", "midterm", "assignment", "final")
    with open("marks.csv", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            {column: row[column] for column in columns}
            for row in reader
        ]


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


if __name__ == "__main__":
    students = read_students()
    if not students:
        print("No student records found.")
    else:
        for student in students:
            marks = []
            error = None
            for column in ("quiz", "midterm", "assignment", "final"):
                raw_mark = student[column]
                if raw_mark is None or not raw_mark.strip():
                    error = "missing or invalid mark."
                    break
                try:
                    mark = float(raw_mark)
                except ValueError:
                    error = "missing or invalid mark."
                    break
                if mark > 100:
                    error = "mark above 100."
                    break
                if mark < 0:
                    error = "invalid mark."
                    break
                marks.append(mark)

            if error:
                print(
                    f"Invalid record for student: {student['name']} "
                    f"({student['student_id']}) - {error}"
                )
                continue

            average = sum(marks) / len(marks)
            grade = calculate_grade(average)
            print(
                f"Name: {student['name']}, "
                f"Average: {average:.2f}, Grade: {grade}"
            )