# Grade Book - Student Management System

Name: [SYEDA RIDA FATIMA]
Registration No: CX-INT-2026-PY-0362

## Description
A command-line Python application for managing student grades across 5
subjects (Math, Physics, English, Computer, Urdu). A teacher can enroll
students, view the full class roster, see class-wide statistics and
rankings, search for a specific student, fix incorrect grades, remove a
student, and save/load all data from a CSV file so nothing is lost
between sessions.

## How to Run
1. Make sure Python 3 is installed
2. Open a terminal in this folder
3. Run:
## Features Implemented
- Enroll a new student with grades for all 5 subjects
- View the full class roster in a formatted table
- Class overview: total students, class average, highest/lowest score,
  pass/fail count, and full rankings (highest to lowest)
- Search for a student by name, showing their full grade card and class rank
- Fix/update a specific subject's grade for any student
- Remove a student from the roster (with confirmation)
- Save and load data automatically using a CSV file
- Input validation for names (no blanks, no duplicates) and grades
  (must be a number between 0-100)

## Sample Output
ID    Name              Math  Phys  Engl  Comp  Urdu  Avg    Result
-------------------------------------------------------------------
100   Ali Khan          95.0  78.0  92.0  88.0  75.0  85.6   PASS
101   Sara Ahmed        60.0  55.0  70.0  65.0  50.0  60.0   PASS
102   Bilal Raza        40.0  45.0  38.0  42.0  35.0  40.0   FAIL

~~~ Class Overview ~~~
Students enrolled : 3
Class average     : 61.87
Top score         : 85.6
Lowest score      : 40.0
Passing           : 2
Failing           : 1

Rankings:
  1) Ali Khan - 85.6 <- top of class
  2) Sara Ahmed - 60.0
  3) Bilal Raza - 40.0
```

## Challenges Faced and How I Solved Them
- **Calculating class rank for a searched student:** I needed to know
  where one specific student stood compared to everyone else. I solved
  this by building a sorted list of (name, average) pairs, then looping
  through it until I found the matching name, counting the position as
  I went.
- **Keeping data consistent between save and load:** Since I'm saving
  grades to a CSV file as text, I made sure to always convert them back
  to numbers (float) when loading, otherwise calculations like the
  class average would fail or give wrong results.
- **Avoiding duplicate students:** I compared names using `.lower()` on
  both sides so that "ali khan" and "Ali Khan" are treated as the same
  person, since users might type names in different cases.

## What I Would Add With More Time
- Letter grades (A/B/C/D/F) shown alongside the numeric average
- A subject-wise class average (e.g., average Math score across all
  students, not just per-student averages)
- The ability to add subjects dynamically instead of using a fixed list
- A simple search that also matches partial names, not just exact matches

## Screenshots
See the `screenshots` folder for:
- Main menu
- Class roster with 5+ students
- Class overview with rankings

## Challenges Faced and How I Solved Them

- **Calculating a specific student's rank within the class:** I needed
  to show where one student stood compared to everyone else when
  searching for them. I solved this by building a list of every
  student's (name, average) pair, sorting it from highest to lowest,
  and then looping through that sorted list until I found the matching
  student, counting their position as I went.

- **Keeping saved data accurate after reloading:** Since grades are
  saved to a CSV file as plain text, I had to remember to convert them
  back into numbers (using `float()`) every time the program loads
  data, otherwise calculations like the class average would break or
  give wrong results the next time the program started.

- **Avoiding duplicate students with different capitalization:** A user
  could type "ali khan" or "Ali Khan" and my program would have treated
  them as two different people. I fixed this by comparing names using
  `.lower()` on both sides before checking for duplicates.

- **Getting my local project properly connected to GitHub:** This was
  actually one of the trickiest parts of the whole project — not the
  coding itself, but the setup. GitHub Desktop initially created my
  repository folder nested inside another folder with the same name
  (`grade system\grade system`), so my files weren't showing up where
  I expected. I had to use "Repository → Show in Explorer" in GitHub
  Desktop to find the exact folder Git was actually tracking, move my
  script into that correct location, and then commit and push again.
  This taught me that Git tracks a specific folder path, not just a
  filename, so it's important to always confirm exactly where your
  local repository lives before assuming a push has worked.

- **Python not running from the terminal at first:** Windows was
  redirecting the `python` command to the Microsoft Store instead of
  running my actual installed Python. I found and disabled the "App
  Execution Aliases" setting for Python in Windows Settings, which
  fixed it permanently.
