# Number Guessing Game & Word Counter

A beginner-friendly Python command-line application built for a Python Programming Internship. It combines two interactive utilities inside a single menu-driven terminal program using only Python's standard library.

## Features

### 1. Number Guessing Game
- Generates a secret number between **1 and 100** using Python's `random` module.
- Gives helpful hints (**"Too high!"** or **"Too low!"**) after each guess.
- Tracks valid attempts with a limit of **10 attempts** per round.
- Awards points based on attempts used (100 points for 1st try, decreasing by 10 points per extra attempt, down to 10 points on the 10th try).
- Validates inputs and rejects empty, non-numeric, or out-of-range guesses without wasting an attempt.
- Reveals the secret number when attempts run out.
- Supports replaying multiple rounds while tracking session stats (rounds played and total score).

### 2. Word Counter
- Reads any plain-text (`.txt`) file using `open()` with a `with` context manager.
- Includes a ready-to-use `sample.txt` file (press Enter at the prompt to analyze it).
- Counts **total lines**, **total words**, **total characters**, and **unique words**.
- Ignores uppercase/lowercase differences (`Python`, `python`, and `PYTHON` count as the same word).
- Handles punctuation cleanly while preserving apostrophes inside contractions and possessives (such as `don't` and `python's`).
- Displays the **top 5 most frequently used words** and a sorted word frequency breakdown.
- Allows analyzing multiple files in a single session.
- Gracefully handles missing files, empty files, directories, permission errors, and unreadable encodings.

### 3. Main Menu
A clean, repeatable terminal menu:
1. Number Guessing Game
2. Word Counter
3. Exit

## Project Structure

```text
Number-Guessing-Game-Word-Counter/
├── main.py       # Complete CLI application
├── sample.txt    # Sample text file for testing the Word Counter
├── README.md     # Project documentation
└── .gitignore    # Ignores Python cache and temporary files
```

## Requirements

- **Python 3.13** (compatible with Python 3.x)
- **No external packages** — uses only Python's standard library (`os`, `random`, `string`).

## How to Run

1. Open a terminal or command prompt.
2. Navigate to the project folder:
   ```bash
   cd Number-Guessing-Game-Word-Counter
   ```
3. Run the application:
   ```powershell
   python main.py
   ```
4. Choose an option from the main menu (`1`, `2`, or `3`).

> **Tip:** In the Word Counter, you can press **Enter** to analyze `sample.txt`, or type/paste the path to another `.txt` file.

## Python Concepts Demonstrated

- **Functions & Modularity:** Breaking the app into small, single-purpose functions.
- **Loops:** `while` loops for game rounds, menus, and input validation; `for` loops for text processing and reporting.
- **Conditionals:** `if`, `elif`, and `else` statements for hints, menu routing, and validation.
- **Randomness:** `random.randint()` to generate the secret number.
- **File Handling:** Safe UTF-8 reading using `open()` and `with` context managers.
- **String Methods:** `.strip()`, `.lower()`, `.replace()`, `.split()`, `.splitlines()`, `.isalnum()`, and `string.punctuation`.
- **Dictionaries & Sorting:** Counting word frequencies with a dictionary and ranking top words with `sorted()`.
- **Exception Handling:** Using `try` / `except` for `ValueError`, `PermissionError`, `IsADirectoryError`, `UnicodeDecodeError`, `OSError`, `KeyboardInterrupt`, and `EOFError` (plus explicit path checks for missing files and directories).
