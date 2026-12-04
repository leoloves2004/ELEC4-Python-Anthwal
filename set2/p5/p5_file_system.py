# Name: Leomhel P. Anthwal
# Section: IV-BSIT-C
# Activity: P5 - Student Information File System
# Date: 2026-11-17
# Reference: Developed with ChatGPT assistance; review and explain before submitting.

import csv
from math import isfinite
from pathlib import Path

# Resolve the data file beside this script, regardless of the working directory.
DATA_FILE = Path(__file__).with_name("students.txt")


def validate_record(record):
    if len(record) != 4:
        raise ValueError("A record must contain exactly four fields.")
    student_id, name, section, raw_average = record
    fields = [student_id.strip(), name.strip(), section.strip()]
    if any(not value or any(c in value for c in "\r\n\x00") for value in fields):
        raise ValueError("ID, full name, and course/section must be nonempty single lines.")
    average = float(raw_average)
    if not isfinite(average) or not 0 <= average <= 100:
        raise ValueError("Average must be a number from 0 to 100.")
    return [*fields, average]


def load_records(filename=DATA_FILE):
    records = []
    ids = set()
    try:
        with open(filename, "r", encoding="utf-8", newline="") as file:
            for line_number, line in enumerate(file, start=1):
                try:
                    row = next(csv.reader([line], delimiter="|", strict=True))
                    record = validate_record(row)
                    if record[0].casefold() in ids:
                        raise ValueError("Duplicate ID.")
                except (ValueError, csv.Error, StopIteration) as error:
                    print(f"Skipped invalid record on line {line_number}: {error}")
                else:
                    records.append(record)
                    ids.add(record[0].casefold())
    except FileNotFoundError:
        print("No students.txt yet. Starting with an empty list.")
    return records


def append_record(record, filename=DATA_FILE):
    with open(filename, "a+", encoding="utf-8", newline="") as file:
        file.seek(0)
        last_line = ""
        for line in file:
            last_line = line

        # Finish the last line before appending if its newline is missing.
        if last_line and not last_line.endswith(("\n", "\r")):
            file.write("\n")
        csv.writer(file, delimiter="|", lineterminator="\n").writerow(record)


def save_records(records, filename=DATA_FILE):
    # Write a temporary file first so a failed write preserves the original data.
    filename = Path(filename)
    temporary_file = filename.with_suffix(".tmp")
    with open(temporary_file, "w", encoding="utf-8", newline="") as file:
        csv.writer(file, delimiter="|", lineterminator="\n").writerows(records)
    temporary_file.replace(filename)


def find_student(records, student_id):
    key = student_id.strip().casefold()
    return next((record for record in records if record[0].casefold() == key), None)


def read_text(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        if value and not any(c in value for c in "\r\n\x00"):
            return value
        print("Enter a nonempty single-line value.")


def read_average(default=None):
    while True:
        raw = input("General average" + (f" [{default}]" if default is not None else "") + ": ")
        if not raw.strip() and default is not None:
            return default
        try:
            average = float(raw)
            if not isfinite(average) or not 0 <= average <= 100:
                raise ValueError
            return average
        except ValueError:
            print("Enter a numeric average from 0 to 100.")


def display_records(records):
    for student_id, name, section, average in records:
        print(f"ID: {student_id} | Name: {name} | Course/Section: {section} | Average: {average:.2f}")
    print(f"Total records: {len(records)}")


def add_student(records):
    student_id = read_text("Student ID: ")
    if find_student(records, student_id) is not None:
        print("That student ID already exists.")
        return
    record = [student_id, read_text("Full name: "), read_text("Course/section: "), read_average()]
    append_record(record)
    records.append(record)
    print("Record saved to students.txt.")


def update_student(records):
    record = find_student(records, input("Student ID to update: "))
    if record is None:
        print("Student not found.")
        return
    print("Press Enter to keep an existing value. Student ID stays the same.")
    updated = [record[0], read_text(f"Full name [{record[1]}]: ", record[1]),
               read_text(f"Course/section [{record[2]}]: ", record[2]), read_average(record[3])]
    updated_records = [updated if item is record else item for item in records]
    save_records(updated_records)
    records[:] = updated_records
    print("Student updated and changes saved.")


def main():
    print("Leomhel P. Anthwal | IV-BSIT-C | P5 Student File System")
    try:
        records = load_records()
    except (OSError, UnicodeError) as error:
        print(f"Cannot load records: {error}")
        return
    print(f"Loaded {len(records)} records from {DATA_FILE.name}.")
    while True:
        print("\n1. Add\n2. Display all\n3. Search by ID\n4. Update\n5. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                add_student(records)
            elif choice == "2":
                display_records(records)
            elif choice == "3":
                record = find_student(records, input("Student ID: "))
                if record is None:
                    print("Student not found.")
                else:
                    display_records([record])
            elif choice == "4":
                update_student(records)
            elif choice == "5":
                break
            else:
                print("Invalid choice. Select 1 to 5.")
        except (OSError, UnicodeError) as error:
            print(f"File operation failed: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram closed.")
