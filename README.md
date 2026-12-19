# Password Strength Checker

## Project Overview

The Password Strength Checker is a beginner-friendly cybersecurity project developed using Python.

The program evaluates a user's password based on selected security criteria and classifies it as Weak, Medium, or Strong.

It also identifies common passwords and provides recommendations to help users improve their password choices.

## Project Objectives

The objectives of this project are to:

- Understand basic password security principles.
- Learn Python string handling.
- Apply conditional statements.
- Identify common password weaknesses.
- Provide recommendations for creating stronger passwords.

## Features

1. **Hidden Password Input:** Uses Python's `getpass` module to hide the password while typing.
2. **Password Length Check:** Checks the number of characters in the password.
3. **Uppercase Detection:** Checks for uppercase letters.
4. **Lowercase Detection:** Checks for lowercase letters.
5. **Number Detection:** Checks for numerical characters.
6. **Special Character Detection:** Checks for special characters.
7. **Common Password Detection:** Compares the password against a small list of commonly used passwords.
8. **Password Classification:** Classifies passwords as Weak, Medium, or Strong.
9. **Security Recommendations:** Provides suggestions for improving password characteristics.

## Technologies Used

- Python
- Visual Studio Code
- Python `getpass` module

## Password Classification Rules

- **Weak:** Passwords found in the common-password list or passwords containing fewer than 8 characters.
- **Strong:** Passwords containing at least 12 characters, including uppercase letters, lowercase letters, numbers, and special characters.
- **Medium:** Passwords that do not meet the Weak or Strong conditions.

## How to Run the Project

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run:

```bash
python password_checker.py
```

5. Enter a password when prompted.

The program will display the password assessment and recommendations.

## Testing

The program was tested using three password examples:

| Test Password | Expected Result | Actual Result |
|---|---|---|
| password123 | Weak | Weak |
| DecoCyber2026@ | Strong | Strong |
| deco2026 | Medium | Medium |

All three test cases produced the expected results.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming fundamentals.
- Password security assessment.
- String manipulation.
- Conditional statements.
- Testing and debugging Python applications.

## Limitations

This project uses a small, manually created list of common passwords. It does not check against a comprehensive database of leaked passwords.

Its classification is based on simple rules and should not be treated as a guarantee of password security.

## Author

Developed as part of my DecodeLabs Cybersecurity Internship.

**Project:** Project 1 – Password Strength Checker.