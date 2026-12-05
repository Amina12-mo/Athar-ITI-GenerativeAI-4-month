import csv


def read_students():
    columns = ("student_id", "name", "quiz", "midterm", "assignment", "final")
    with open("marks.csv", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            {column: row[column] for column in columns}
            for row in reader
        ]


if __name__ == "__main__":
    students = read_students()
    if not students:
        print("No student records found.")
    else:
        for student in students:
            print(student["name"])