"""
Number Guessing Game & Word Counter
A beginner-friendly Python command-line application featuring:
1. Number Guessing Game with hints, attempt limits, scoring, and replay.
2. Word Counter for analyzing .txt files and displaying word frequencies.
"""

import os
import random
import string

# Game configuration constants
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 10
POINTS_PER_REMAINING_ATTEMPT = 10

# Word counter configuration constants
DEFAULT_SAMPLE_FILE = "sample.txt"
TOP_WORDS_COUNT = 5
MAX_FULL_FREQUENCY_DISPLAY = 25


def print_header(title):
    """Display a clean section banner."""
    border = "=" * 46
    print(f"\n{border}")
    print(f"  {title}")
    print(border)


def ask_yes_no(prompt):
    """Prompt the user until a valid yes/no response is entered."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' for yes or 'n' for no.")


# ---------------------------------------------------------------------------
# Module 1: Number Guessing Game
# ---------------------------------------------------------------------------

def calculate_score(attempts, max_attempts=MAX_ATTEMPTS):
    """
    Award points based on how many attempts were used.
    With 10 max attempts: 1 attempt = 100 pts, 2 = 90 pts, ..., 10 = 10 pts.
    """
    if 1 <= attempts <= max_attempts:
        return (max_attempts - attempts + 1) * POINTS_PER_REMAINING_ATTEMPT
    return 0


def get_valid_guess(min_num, max_num, attempt_number, max_attempts):
    """Ask the user for a whole number within the allowed range."""
    while True:
        prompt = (
            f"Attempt {attempt_number}/{max_attempts} - "
            f"Enter your guess ({min_num}-{max_num}): "
        )
        raw_input_value = input(prompt).strip()

        if not raw_input_value:
            print("Input cannot be empty. Please enter a whole number.")
            continue

        try:
            guess = int(raw_input_value)
        except ValueError:
            print("Invalid input! Please enter a whole number (no letters or decimals).")
            continue

        if guess < min_num or guess > max_num:
            print(f"Out of range! Please enter a number between {min_num} and {max_num}.")
            continue

        return guess


def play_number_guessing_round(
    min_num=MIN_NUMBER,
    max_num=MAX_NUMBER,
    max_attempts=MAX_ATTEMPTS,
):
    """Play one round of the Number Guessing Game and return the score earned."""
    secret_number = random.randint(min_num, max_num)
    attempts = 0

    print(f"\nI have picked a secret number between {min_num} and {max_num}.")
    print(f"You have {max_attempts} attempts to guess it. Good luck!\n")

    while attempts < max_attempts:
        # Invalid guesses are handled inside get_valid_guess and do not use an attempt
        guess = get_valid_guess(min_num, max_num, attempts + 1, max_attempts)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            score = calculate_score(attempts, max_attempts)
            attempt_word = "attempt" if attempts == 1 else "attempts"
            print(f"\nCongratulations! You guessed {secret_number} correctly!")
            print(f"Attempts used: {attempts} {attempt_word}")
            print(f"Score earned:  {score} points")
            return score

        remaining = max_attempts - attempts
        if remaining > 0:
            attempt_word = "attempt" if remaining == 1 else "attempts"
            print(f"Remaining: {remaining} {attempt_word}.\n")

    print("\nGame Over! You ran out of attempts.")
    print(f"The correct number was: {secret_number}")
    print("Score earned: 0 points")
    return 0


def run_number_guessing_game():
    """Run the Number Guessing Game loop with replay support."""
    print_header("NUMBER GUESSING GAME")
    print(f"Rules:")
    print(f"- Guess the secret number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print(f"- You have a maximum of {MAX_ATTEMPTS} valid attempts per round.")
    print(f"- Scoring: 1st try = {MAX_ATTEMPTS * POINTS_PER_REMAINING_ATTEMPT} pts, "
          f"minus {POINTS_PER_REMAINING_ATTEMPT} pts for each extra attempt.")

    rounds_played = 0
    total_score = 0

    while True:
        score = play_number_guessing_round()
        rounds_played += 1
        total_score += score

        print(f"\nSession Stats -> Rounds played: {rounds_played} | Total score: {total_score} pts")
        if not ask_yes_no("\nDo you want to play again? (y/n): "):
            print(
                f"\nThanks for playing! Final session score: "
                f"{total_score} points across {rounds_played} round(s)."
            )
            break


# ---------------------------------------------------------------------------
# Module 2: Word Counter
# ---------------------------------------------------------------------------

def get_default_sample_path():
    """Return the path to sample.txt located next to main.py."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, DEFAULT_SAMPLE_FILE)


def extract_words(text):
    """
    Convert text to lowercase, handle punctuation, and return a list of words.
    Apostrophes inside contractions/possessives (e.g., don't, python's) are kept.
    """
    # Normalize curly apostrophes and include common typographic punctuation
    normalized_text = text.lower().replace("\u2019", "'")
    extra_punctuation = "\u201c\u201d\u2018\u2014\u2013\u2026"
    cleaned_chars = []

    for index, char in enumerate(normalized_text):
        if char == "'":
            has_prev = index > 0 and normalized_text[index - 1].isalnum()
            has_next = (
                index + 1 < len(normalized_text)
                and normalized_text[index + 1].isalnum()
            )
            if has_prev and has_next:
                cleaned_chars.append(char)
            else:
                cleaned_chars.append(" ")
        elif char in string.punctuation or char in extra_punctuation:
            # Replace punctuation with a space so adjacent words split cleanly
            cleaned_chars.append(" ")
        else:
            cleaned_chars.append(char)

    return "".join(cleaned_chars).split()


def count_word_frequency(words):
    """Return a dictionary mapping each word to how many times it appears."""
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency


def get_top_words(frequency, limit=TOP_WORDS_COUNT):
    """Return the top frequent words sorted by count descending, then A-Z."""
    sorted_items = sorted(
        frequency.items(),
        key=lambda item: (-item[1], item[0]),
    )
    return sorted_items[:limit]


def analyze_text_file(file_path):
    """
    Read and analyze a text file.
    Returns (stats_dict, None) on success, or (None, error_message) on failure.
    """
    if not file_path:
        return None, "File path cannot be empty."

    if os.path.isdir(file_path):
        return None, f"'{file_path}' is a directory, not a text file."

    if not os.path.exists(file_path):
        return None, f"File not found: '{file_path}'. Please check the path and try again."

    warning = None
    if not file_path.lower().endswith(".txt"):
        warning = "Note: The selected file does not have a .txt extension. Reading as plain text."

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
    except PermissionError:
        return None, f"Permission denied: unable to read '{file_path}'."
    except IsADirectoryError:
        return None, f"'{file_path}' is a directory, not a text file."
    except UnicodeDecodeError:
        return None, (
            f"Unable to read '{file_path}' as UTF-8 text. "
            "Please select a valid plain-text (.txt) file."
        )
    except OSError as error:
        return None, f"Could not read '{file_path}': {error}"

    words = extract_words(content)
    frequency = count_word_frequency(words)
    top_words = get_top_words(frequency, TOP_WORDS_COUNT)

    stats = {
        "file_path": file_path,
        "total_words": len(words),
        "total_characters": len(content),
        "total_lines": len(content.splitlines()),
        "unique_words": len(frequency),
        "frequency": frequency,
        "top_words": top_words,
        "is_empty": len(content) == 0,
        "warning": warning,
    }
    return stats, None


def display_word_counter_results(stats):
    """Display the analyzed statistics and word frequencies clearly."""
    if stats["warning"]:
        print(f"\n{stats['warning']}")

    print("\n--- Analysis Report ---")
    print(f"File             : {stats['file_path']}")
    print(f"Total Lines      : {stats['total_lines']}")
    print(f"Total Words      : {stats['total_words']}")
    print(f"Total Characters : {stats['total_characters']}")
    print(f"Unique Words     : {stats['unique_words']}")

    if stats["is_empty"]:
        print("\nThis file is empty. Add some text and try again.")
        return

    if stats["total_words"] == 0:
        print("\nNo words found (the file contains only whitespace or punctuation).")
        return

    print(f"\nTop {TOP_WORDS_COUNT} Most Frequently Used Words:")
    for rank, (word, count) in enumerate(stats["top_words"], start=1):
        times_label = "time" if count == 1 else "times"
        print(f"  {rank}. {word:<15} -> {count} {times_label}")

    print("\nWord Frequency Breakdown:")
    sorted_all = sorted(
        stats["frequency"].items(),
        key=lambda item: (-item[1], item[0]),
    )
    if len(sorted_all) <= MAX_FULL_FREQUENCY_DISPLAY:
        for word, count in sorted_all:
            print(f"  - {word:<15} : {count}")
    else:
        for word, count in sorted_all[:MAX_FULL_FREQUENCY_DISPLAY]:
            print(f"  - {word:<15} : {count}")
        remaining = len(sorted_all) - MAX_FULL_FREQUENCY_DISPLAY
        print(f"  ... and {remaining} more unique word(s).")


def run_word_counter():
    """Run the Word Counter tool loop allowing repeated file analysis."""
    print_header("WORD COUNTER")
    print("Analyze any plain-text (.txt) file for words, characters, lines, and frequency.")
    print(f"Press Enter to use the included sample file ({DEFAULT_SAMPLE_FILE}).")

    while True:
        user_path = input("\nEnter path to a .txt file (or press Enter for sample.txt): ").strip()
        # Remove surrounding quotes if a user pastes a quoted Windows path
        user_path = user_path.strip('"').strip("'")

        file_path = user_path if user_path else get_default_sample_path()
        stats, error = analyze_text_file(file_path)

        if error:
            print(f"\nError: {error}")
        else:
            display_word_counter_results(stats)

        if not ask_yes_no("\nDo you want to analyze another text file? (y/n): "):
            print("\nReturning to the main menu...")
            break


# ---------------------------------------------------------------------------
# Main Menu
# ---------------------------------------------------------------------------

def display_main_menu():
    """Print the main application menu."""
    print_header("NUMBER GUESSING GAME & WORD COUNTER")
    print("  1. Number Guessing Game")
    print("  2. Word Counter")
    print("  3. Exit")
    print("=" * 46)


def main():
    """Run the main application loop until the user chooses Exit."""
    while True:
        display_main_menu()
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            run_number_guessing_game()
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("\nThank you for using Number Guessing Game & Word Counter. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nApplication closed. Goodbye!")
