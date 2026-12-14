"""A menu-driven student records manager."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path


DATA_FILE = Path(__file__).with_name("students.json")


@dataclass
class Student:
    student_id: str
    name: str
    test_scores: list[float]

    @property
    def average(self) -> float | None:
        if not self.test_scores:
            return None
        return sum(self.test_scores) / len(self.test_scores)

    @property
    def grade(self) -> str:
        if self.average is None:
            return "N/A"
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"


def load_students() -> dict[str, Student]:
    if not DATA_FILE.exists():
        return {}

    try:
        with DATA_FILE.open(encoding="utf-8") as data_file:
            records = json.load(data_file)
        students = {}
        for record in records:
            student = Student(
                student_id=str(record["student_id"]).strip(),
                name=str(record["name"]).strip(),
                test_scores=[float(score) for score in record["test_scores"]],
            )
            if not student.student_id or not student.name:
                raise ValueError("Student IDs and names cannot be empty.")
            if any(score < 0 or score > 100 for score in student.test_scores):
                raise ValueError("Test scores must be between 0 and 100.")
            if student.student_id in students:
                raise ValueError(f"Duplicate student ID: {student.student_id}")
            students[student.student_id] = student
        return students
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise RuntimeError(f"Could not load {DATA_FILE}: {error}") from error


def save_students(students: dict[str, Student]) -> None:
    try:
        with DATA_FILE.open("w", encoding="utf-8") as data_file:
            json.dump(
                [asdict(student) for student in students.values()],
                data_file,
                indent=2,
            )
            data_file.write("\n")
    except OSError as error:
        raise RuntimeError(f"Could not save {DATA_FILE}: {error}") from error


def prompt_score() -> float:
    while True:
        try:
            score = float(input("Test score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Enter a number between 0 and 100.")


def show_student(student: Student) -> None:
    scores = ", ".join(f"{score:g}" for score in student.test_scores) or "No scores"
    average = f"{student.average:.2f}" if student.average is not None else "N/A"
    print(
        f"{student.student_id} | {student.name} | Scores: {scores} | "
        f"Average: {average} | Grade: {student.grade}"
    )


def main() -> None:
    try:
        students = load_students()
    except RuntimeError as error:
        print(error)
        return

    actions = {
        "1": "Add student",
        "2": "Update student name",
        "3": "Record test score",
        "4": "View all students",
        "5": "Find student",
        "6": "Remove student",
        "7": "Exit",
    }

    while True:
        print("\nStudent Records Manager")
        for number, action in actions.items():
            print(f"{number}. {action}")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Student name: ").strip()
            if not student_id or not name:
                print("Student ID and name are required.")
            elif student_id in students:
                print("That student ID already exists.")
            else:
                students[student_id] = Student(student_id, name, [])
                save_students(students)
                print(f"Added {name}.")
        elif choice == "2":
            student_id = input("Student ID: ").strip()
            if student_id not in students:
                print("Student not found.")
                continue
            name = input("New student name: ").strip()
            if not name:
                print("Name cannot be empty.")
            else:
                students[student_id].name = name
                save_students(students)
                print("Student name updated.")
        elif choice == "3":
            student_id = input("Student ID: ").strip()
            if student_id not in students:
                print("Student not found.")
                continue
            students[student_id].test_scores.append(prompt_score())
            save_students(students)
            print("Test score recorded.")
        elif choice == "4":
            if not students:
                print("No student records found.")
            else:
                for student in students.values():
                    show_student(student)
        elif choice == "5":
            student_id = input("Student ID: ").strip()
            student = students.get(student_id)
            if student is None:
                print("Student not found.")
            else:
                show_student(student)
        elif choice == "6":
            student_id = input("Student ID to remove: ").strip()
            if student_id not in students:
                print("Student not found.")
            else:
                removed = students.pop(student_id)
                save_students(students)
                print(f"Removed {removed.name}.")
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
