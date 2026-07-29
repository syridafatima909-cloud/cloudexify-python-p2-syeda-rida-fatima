# Grade Book - Student Management System
# CloudExify Python Internship 2026 - Month 1 Project 2
# Made by: [SYEDA RIDA FATIMA]
# Reg No: CX-INT-2026-PY-0362
#
# This program lets a teacher keep track of student grades for 5 subjects,
# see class rankings, search for a student, fix a wrong grade, and save
# everything to a file so nothing gets lost.

import csv
import os

SUBJECTS = ["Math", "Physics", "English", "Computer", "Urdu"]
PASSING_SCORE = 50
DATA_FILE = "gradebook_data.csv"

roster = []          # this holds every student record
id_counter = 100      # starting ID from 100 instead of 1, just a personal choice


def get_average(grade_dict):
    """Small helper used everywhere so I don't repeat this math 5 times."""
    total_marks = 0
    for mark in grade_dict.values():
        total_marks = total_marks + mark
    return total_marks / len(grade_dict)


def pass_or_fail(average):
    if average >= PASSING_SCORE:
        return "PASS"
    return "FAIL"


def enroll_student():
    global id_counter

    print("\n~~~ Enroll a New Student ~~~")
    student_name = input("Full name: ").strip()

    if student_name == "":
        print("Name can't be blank, try again.")
        return

    for person in roster:
        if person["name"].lower() == student_name.lower():
            print(student_name, "is already enrolled!")
            return

    marks = {}
    print("Now enter marks out of 100 for each subject:")

    for subject in SUBJECTS:
        while True:
            entry = input("   " + subject + " -> ")
            try:
                mark = float(entry)
            except ValueError:
                print("   That's not a number, try again.")
                continue

            if mark < 0 or mark > 100:
                print("   Marks should be between 0 and 100.")
                continue

            marks[subject] = mark
            break

    record = {
        "id": id_counter,
        "name": student_name,
        "marks": marks
    }

    roster.append(record)
    id_counter += 1

    avg = get_average(marks)
    print("\nDone! " + student_name + "'s average is", round(avg, 1), "->", pass_or_fail(avg))


def show_roster():
    print("\n~~~ Class Roster ~~~")

    if len(roster) == 0:
        print("Nobody is enrolled yet.")
        return

    title_row = "ID".ljust(6) + "Name".ljust(18)
    for subject in SUBJECTS:
        title_row += subject[0:4].ljust(6)
    title_row += "Avg".ljust(7) + "Result"
    print(title_row)
    print("-" * len(title_row))

    for person in roster:
        avg = get_average(person["marks"])
        row = str(person["id"]).ljust(6) + person["name"].ljust(18)
        for subject in SUBJECTS:
            row += str(person["marks"].get(subject, 0)).ljust(6)
        row += str(round(avg, 1)).ljust(7) + pass_or_fail(avg)
        print(row)


def find_student():
    print("\n~~~ Find a Student ~~~")

    if len(roster) == 0:
        print("Nobody is enrolled yet.")
        return

    query = input("Type the name you're looking for: ").strip().lower()

    match = None
    for person in roster:
        if person["name"].lower() == query:
            match = person
            break

    if match is None:
        print("Couldn't find anyone by that name.")
        return

    avg = get_average(match["marks"])

    print("\nName :", match["name"])
    print("ID   :", match["id"])
    print("Marks:")
    for subject in SUBJECTS:
        print("   " + subject + ":", match["marks"].get(subject, 0))
    print("Average:", round(avg, 1))
    print("Result :", pass_or_fail(avg))

    # figure out where they rank among everyone
    standings = []
    for person in roster:
        standings.append((person["name"], get_average(person["marks"])))
    standings.sort(key=lambda item: item[1], reverse=True)

    position = 1
    for name, score in standings:
        if name.lower() == match["name"].lower():
            print("Rank in class:", position, "of", len(roster))
            break
        position += 1


def class_overview():
    print("\n~~~ Class Overview ~~~")

    if len(roster) == 0:
        print("No data to show yet.")
        return

    standings = []
    for person in roster:
        standings.append((person["name"], get_average(person["marks"])))
    standings.sort(key=lambda item: item[1], reverse=True)

    scores_only = []
    for name, score in standings:
        scores_only.append(score)

    class_avg = sum(scores_only) / len(scores_only)
    top_score = max(scores_only)
    bottom_score = min(scores_only)

    passing_count = 0
    for score in scores_only:
        if score >= PASSING_SCORE:
            passing_count += 1
    failing_count = len(scores_only) - passing_count

    print("Students enrolled :", len(roster))
    print("Class average     :", round(class_avg, 2))
    print("Top score         :", round(top_score, 2))
    print("Lowest score      :", round(bottom_score, 2))
    print("Passing           :", passing_count)
    print("Failing           :", failing_count)

    print("\nRankings:")
    place = 1
    for name, score in standings:
        tag = ""
        if place == 1:
            tag = " <- top of class"
        print("  " + str(place) + ") " + name + " - " + str(round(score, 2)) + tag)
        place += 1


def fix_a_grade():
    print("\n~~~ Fix a Grade ~~~")

    if len(roster) == 0:
        print("Nobody is enrolled yet.")
        return

    show_roster()
    id_input = input("\nWhich student ID needs a fix? ")

    if not id_input.isdigit():
        print("That's not a valid ID.")
        return

    wanted_id = int(id_input)
    person = None
    for p in roster:
        if p["id"] == wanted_id:
            person = p
            break

    if person is None:
        print("No student has that ID.")
        return

    print("\nCurrent marks for " + person["name"] + ":")
    for subject in SUBJECTS:
        print("   " + subject + ":", person["marks"].get(subject, 0))

    subject_input = input("\nWhich subject to fix? ").strip()

    real_subject = None
    for subject in SUBJECTS:
        if subject.lower() == subject_input.lower():
            real_subject = subject
            break

    if real_subject is None:
        print("That's not one of the subjects.")
        return

    while True:
        new_mark_input = input("New mark for " + real_subject + ": ")
        try:
            new_mark = float(new_mark_input)
        except ValueError:
            print("Enter a number please.")
            continue

        if new_mark < 0 or new_mark > 100:
            print("Marks should be between 0 and 100.")
            continue

        break

    person["marks"][real_subject] = new_mark
    print("Updated!", person["name"] + "'s", real_subject, "grade is now", new_mark)


def remove_student():
    print("\n~~~ Remove a Student ~~~")

    if len(roster) == 0:
        print("Nobody is enrolled yet.")
        return

    show_roster()
    id_input = input("\nWhich student ID do you want to remove? ")

    if not id_input.isdigit():
        print("That's not a valid ID.")
        return

    wanted_id = int(id_input)

    for p in roster:
        if p["id"] == wanted_id:
            sure = input("Remove " + p["name"] + " from the roster? (y/n): ")
            if sure.lower() == "y":
                roster.remove(p)
                print("Removed.")
            else:
                print("Cancelled, nothing removed.")
            return

    print("No student has that ID.")


def save_data():
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name"] + SUBJECTS)
        for person in roster:
            line = [person["id"], person["name"]]
            for subject in SUBJECTS:
                line.append(person["marks"].get(subject, 0))
            writer.writerow(line)

    print("Saved", len(roster), "student(s) to", DATA_FILE)


def load_data():
    global id_counter

    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            marks = {}
            for subject in SUBJECTS:
                marks[subject] = float(row[subject])

            person = {
                "id": int(row["ID"]),
                "name": row["Name"],
                "marks": marks
            }
            roster.append(person)

            if int(row["ID"]) >= id_counter:
                id_counter = int(row["ID"]) + 1


def print_menu():
    print("\n#################################")
    print("      GRADE BOOK - MAIN MENU")
    print("#################################")
    print(" 1) Enroll new student")
    print(" 2) Show class roster")
    print(" 3) Class overview & rankings")
    print(" 4) Find a student")
    print(" 5) Fix a grade")
    print(" 6) Remove a student")
    print(" 7) Save data")
    print(" 8) Save and quit")
    print("#################################")


def run():
    print("Starting up... loading any saved data.")
    load_data()
    print("Found", len(roster), "student(s) already saved.")

    while True:
        print_menu()
        pick = input("Pick an option (1-8): ").strip()

        if pick == "1":
            enroll_student()
        elif pick == "2":
            show_roster()
        elif pick == "3":
            class_overview()
        elif pick == "4":
            find_student()
        elif pick == "5":
            fix_a_grade()
        elif pick == "6":
            remove_student()
        elif pick == "7":
            save_data()
        elif pick == "8":
            save_data()
            print("Saved everything. See you next time!")
            break
        else:
            print("Please pick a number from 1 to 8.")


run()
