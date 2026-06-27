# Secure Password Generator

## Project Overview

Secure Password Generator is a Python-based desktop application developed using Tkinter. The application helps users create strong and random passwords based on customizable security requirements. It provides an easy-to-use graphical interface where users can generate passwords, evaluate password strength, copy passwords directly to the clipboard, and maintain a history of generated passwords.

The project demonstrates the implementation of randomization techniques, graphical user interface design, user input validation, file handling, and password security concepts in Python.

---

## Features

### Random Password Generation

Generate secure and random passwords instantly.

### Custom Password Length

Users can specify the desired password length according to their requirements.

### Character Type Selection

Users can choose whether to include:

* Uppercase and lowercase letters
* Numbers
* Special symbols

### Exclude Similar Characters

Avoid confusing characters such as:

* 0 (Zero)
* O (Capital O)
* I (Capital I)
* l (Lowercase L)
* 1 (One)

### Password Strength Indicator

The application evaluates the generated password and displays its strength as:

* Weak
* Medium
* Strong

### Clipboard Integration

Generated passwords can be copied directly to the system clipboard with a single click.

### Password History

All generated passwords are recorded within the application for reference.

### Save History

Password history can be saved to a text file for future use.

---

## Technologies Used

* Python 3.x
* Tkinter (GUI Development)
* Random Module
* String Module
* Pyperclip
* File Handling

---

## Project Structure

```text
PasswordGenerator/
│
├── main.py
├── password_history.txt
├── README.md

```
---

## Installation

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

---

### Step 2: Install Required Package

Install Pyperclip:

```bash
pip install pyperclip
```

---

### Step 3: Run the Application

Navigate to the project directory and execute:

```bash
python main.py
```

---

## Working Procedure

1. Launch the application.
2. Enter the desired password length.
3. Select character types to include.
4. Choose whether to exclude similar characters.
5. Click the "Generate Password" button.
6. View the generated password.
7. Check the password strength indicator.
8. Copy the password using the copy button.
9. Save password history if required.

---

## Password Strength Evaluation

The application analyzes:

* Password length
* Presence of uppercase letters
* Presence of lowercase letters
* Presence of numbers
* Presence of symbols

Based on these factors, the password is categorized as:

| Score  | Strength |
| ------ | -------- |
| Low    | Weak     |
| Medium | Medium   |
| High   | Strong   |

---

## Key Concepts Implemented

### Randomization

Random characters are selected using Python's random module to create secure passwords.

### User Input Validation

The application validates user inputs to ensure valid password lengths and character selections.

### Character Set Handling

Different character categories are managed separately and combined according to user preferences.

### GUI Design

Tkinter is used to create a simple and user-friendly graphical interface.

### File Handling

Generated password history can be saved and retrieved using text files.

### Clipboard Operations

Pyperclip enables quick copying of generated passwords to the clipboard.

---

## Advantages

* Easy to use
* Fast password generation
* Improved account security
* Customizable password creation
* Password strength analysis
* Clipboard support
* Password history management

---

## Future Enhancements

* Dark mode interface
* Password entropy calculation
* Export history to PDF
* Encrypted password storage
* Multiple password generation at once
* Password expiration reminders
* Advanced security rule customization

---

## Learning Outcomes

Through this project, the following concepts were learned:

* Python Programming
* GUI Development with Tkinter
* Random Number Generation
* String Manipulation
* User Input Validation
* Clipboard Integration
* File Handling
* Software Design Principles

---

## Author

**Adithya Gajadi**

Internship Pursuing Student

Python GUI Project – Secure Password Generator

---

## Conclusion

Secure Password Generator is a practical Python application that helps users create strong and secure passwords while providing customization, password strength evaluation, history tracking, and clipboard integration. The project serves as an excellent example of combining security concepts with graphical user interface development in Python.
