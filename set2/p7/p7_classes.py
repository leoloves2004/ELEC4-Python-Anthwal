# Name: Leomhel P. Anthwal
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: 2026-11-17
# Reference: Developed with ai assistance and youtube; review and explain before submitting.

from math import isfinite


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        try:
            value = float(grade)
        except (TypeError, ValueError):
            raise ValueError("Grade must be a number from 0 to 100.") from None
        if not isfinite(value) or not 0 <= value <= 100:
            raise ValueError("Grade must be a number from 0 to 100.")
        self.__grade = value

    def update_information(self, name=None, grade=None):
        if name is not None and not name.strip():
            raise ValueError("Name cannot be blank.")
        if grade is not None:
            self.set_grade(grade)
        if name is not None:
            self.name = name.strip()

    def display_information(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.get_grade():.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        if any(existing.student_id == student.student_id for existing in self.students):
            raise ValueError("Student ID already enrolled.")
        self.students.append(student)

    def list_students(self):
        print(f"\nSection: {self.name} | {self.subject.code}: {self.subject.title}")
        for student in self.students:
            student.display_information()
        print(f"Total students: {len(self.students)}")


def main():
    print("Leomhel P. Anthwal | IV-BSIT-C | P7 School System")
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT-C", subject)
    students = [Student("2026-001", "Leomhel P. Anthwal", 89),
                Student("2026-002", "Maria Santos", 82),
                Student("2026-003", "Juan Cruz", 76)]
    for student in students:
        section.add_student(student)
    print("Original records:")
    section.list_students()
    print("\nUpdating Maria Santos from 82 to 91...")
    students[1].update_information(grade=91)
    try:
        students[1].set_grade(120)
    except ValueError as error:
        print(f"Rejected invalid update: {error}")
    print("\nUpdated records (the rejected update preserves the valid grade):")
    section.list_students()


if __name__ == "__main__":
    main()
