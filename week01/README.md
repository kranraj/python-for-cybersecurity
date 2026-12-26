
# Week 01 - Python Fundamentals

## Day 01: Variables and Data Types

### What I learned

Today I learned the basics of Python variables and data types.

Topics covered:
- Variables
- Strings (str)
- Integers (int)
- Booleans (bool)
- Lists (list)
- The type() function

### Project

Created a basic Python program to store cybersecurity-related information.

### Skills practiced

- Storing sample passwords as strings
- Counting failed login attempts
- Representing account lock status
- Storing network protocols in a list
- Checking Python data types

### How to run

```bash
python day01_variables.py
```

### Learning progress

Day 01 completed.

Next: Python operators and conditional statements.

## Day 2 - Python Operators and Conditional Statements

### Topics Learned
- Comparison operators (`>=`, `>`, `==`)
- Conditional statements (`if`, `elif`, `else`)
- Boolean values (`True` and `False`)
- How to make decisions in Python

### Cybersecurity Project: Login Security Checker

Created a simple Python program that checks failed login attempts and determines whether an account should be locked.

### Project Features
- Checks the number of failed login attempts.
- Displays a warning when there are too many failed attempts.
- Locks the account when the failed-attempt threshold is reached.
- Displays whether the account is active or locked.

### Skills Practiced
- Variables
- Comparison operators
- Conditional statements
- Boolean logic
- Basic login security concepts

### How to Run
```bash
python day02_login_checker.py
```

### Learning Outcome
Learned how Python conditional statements can be used to make security decisions, such as detecting repeated failed login attempts and identifying accounts that should be locked.

**Progress:** Day 2 of 24 completed.

## Day 3 – Python Lists and Loops

**File:** `day03_failed_login_analyzer.py`

### Topics Learned
- Python lists
- `for` loops
- `if` conditions inside loops
- Counter variables
- `+= 1` operator

### Project: Failed Login Analyzer

Created a Python program that analyzes multiple failed login attempts and identifies suspicious activity.

### Project Features
- Stores multiple login attempt values in a list.
- Uses a `for` loop to check every value.
- Identifies suspicious activity when failed attempts are 5 or more.
- Uses `suspicious_count += 1` to count suspicious events.
- Displays the total number of suspicious events.

### Sample Output
```text
===== FAILED LOGIN ANALYZER =====
Failed attempts: 2
Failed attempts: 5
Warning: Suspicious login activity!
Failed attempts: 1
Failed attempts: 7
Warning: Suspicious login activity!
Failed attempts: 3
Failed attempts: 8
Warning: Suspicious login activity!
Failed attempts: 2
Failed attempts: 6
Warning: Suspicious login activity!
----------------------------
Total suspicious events: 4
```

### Learning Outcome
Learned how to use Python lists, loops, conditions, and counters to analyze multiple security events.

### How to Run
```bash
python day03_failed_login_analyzer.py
```

**Status:** Completed


# Day 4 - Python Strings, Numbers and User Input

## Topics Covered
- Python strings
- String methods
- Python data types
- Integers and floats
- User input using input()
- Type conversion
- String concatenation
- Python f-strings
- Basic string analysis

## Cybersecurity Project
### Password Strength Checker

Created a beginner-friendly Python program that analyzes a test password using:

- Password length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

The program calculates a basic password strength score.

## Practical Exercises
1. Username Analyzer
2. Port Number Analyzer
3. Login Information Reporter
4. Password Checker Improvement

## Skills Learned
- Working with strings
- Handling user input
- Converting data types
- Using string methods
- Applying basic conditions
- Building a simple cybersecurity utility

## Tools Used
- Python 3
- Visual Studio Code
- Windows 11

## Learning Status
Day 4: Completed (after finishing exercises and quiz)
