# Hangman Game

A command-line Hangman game developed in Python, featuring UK city-themed word guessing, ASCII art visualisation, and progressive difficulty through a 6-stage gallows animation.

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Development Process](#development-process)
- [Installation & Setup](#installation--setup)
- [Usage Guide](#usage-guide)
- [Technical Implementation](#technical-implementation)
- [Known Limitations](#known-limitations)
- [Future Enhancements](#future-enhancements)
- [Acknowledgements](#acknowledgements)

---

## 🎯 Project Overview

This project was developed as part of an academic assessment to create a functional, text-based word guessing game in Python. The game challenges players to identify a hidden UK city name by guessing individual letters, with an ASCII art gallows that progressively builds with each incorrect guess.

The system is entirely self-contained, requires no external libraries, and runs directly from the command line on any platform supporting Python 3.

**Development Timeline:** January – February 2026 (Approximately 2 weeks)

---

## ✨ Features

### Core Gameplay
- **Random Word Selection:** A UK city is chosen at random at the start of each round
- **Letter-by-Letter Guessing:** Players guess one letter at a time
- **Progress Display:** Correctly guessed letters are revealed in position; unguessed letters appear as underscores
- **Win / Loss Detection:** The game automatically detects when the player has won or exhausted their attempts

### Visual Feedback
- **7-Stage ASCII Art:** A gallows and figure are drawn progressively with each wrong guess, from an empty frame through to a fully drawn figure
- **Wrong Guess Counter:** A live counter displays current wrong guesses against the maximum allowed (e.g. `2/6`)
- **Inline Feedback:** Each guess is immediately confirmed as correct or incorrect with a clear symbol (✓ / ✗)

### Input Validation
- **Single Character Enforcement:** The game rejects inputs longer than one character or inputs that are not alphabetic
- **Duplicate Guess Detection:** Players are warned if they attempt to guess a letter they have already submitted
- **Case Normalisation:** All input is automatically converted to lowercase for consistent comparison

### Replay System
- **Play Again Prompt:** Upon game over (win or loss), the player is asked whether they wish to play again
- **Seamless Restart:** Accepting relaunches the game with a freshly selected word and reset state

---

## 🏗️ System Architecture

### Programme Structure

The entire game is contained within a single Python file with no external dependencies:

```
hangman.py
├── words[]              – Static list of 12 UK city names
├── hangman_stages[]     – List of 7 multi-line ASCII art strings
└── play_hangman()       – Core game loop function (recursive restart)
```

### Word List

The word pool consists of 12 cities and towns across Great Britain:

```python
words = [
    'london', 'nottingham', 'bristol', 'cardiff',
    'sheffield', 'glasgow', 'boston', 'liverpool',
    'manchester', 'edinburgh', 'birmingham', 'brighton'
]
```

### State Variables

Each call to `play_hangman()` initialises the following local variables:

| Variable | Type | Description |
|---|---|---|
| `word` | `str` | The randomly selected city for the current round |
| `guessed_letters` | `list` | All letters the player has submitted so far |
| `wrong_guesses` | `int` | Running count of incorrect guesses (0–6) |
| `max_wrong` | `int` | Maximum permitted wrong guesses, fixed at 6 |
| `display` | `str` | The current revealed/hidden representation of the word |

### ASCII Art Stages

The `hangman_stages` list contains 7 strings indexed 0–6. Stage `0` is displayed at the start of each turn (before any wrong guesses); stage `6` is the completed figure shown upon defeat. The index directly maps to the value of `wrong_guesses`, ensuring the correct visual is always displayed.

---

## 🔨 Development Process

### Phase 1: Word List and Random Selection
The project began by curating a list of recognisable UK cities and implementing random selection using Python's built-in `random` module. Care was taken to select cities of varying lengths to ensure differing difficulty levels across rounds.

### Phase 2: ASCII Art Design
The seven-stage gallows and figure were hand-crafted as multi-line strings. Each stage builds on the previous one, adding one body part per wrong guess. Consistent spacing and alignment were maintained across all stages to prevent visual shifting in the terminal.

### Phase 3: Game Loop and Display Logic
The core `while` loop was constructed to run until either the player wins or exhausts their six attempts. The `display` string is reconstructed each iteration by iterating over the target word and substituting guessed letters in their correct positions.

### Phase 4: Input Validation
Validation logic was added to handle three classes of invalid input: non-alphabetic characters, inputs of more than one character, and previously guessed letters. Each case produces a specific error message and continues the loop without consuming a guess.

### Phase 5: Win/Loss Conditions and Replay
The win condition checks whether any underscore characters remain in the `display` string. The loss condition is handled by the `while` loop's exit condition. Both outcomes trigger the play-again prompt, which uses a recursive call to restart the game cleanly.

### Challenges Overcome

#### 1. Display String Reconstruction
**Problem:** Maintaining and updating a partially revealed word required careful iteration logic to avoid index errors or incorrect substitutions.

**Solution:**
- The `display` string is rebuilt from scratch on every iteration of the game loop
- A simple `for` loop iterates over each character in `word`, appending either the letter (if guessed) or `'_ '` (if not)
- This approach eliminates the need for index tracking and is robust against repeated guesses

#### 2. ASCII Art Alignment
**Problem:** Multi-line strings in Python are sensitive to indentation. Inconsistent whitespace caused the gallows to render incorrectly in the terminal.

**Solution:**
- Each stage string was written with explicit leading newlines and consistent spacing
- Stages were tested individually in the terminal before being added to the list
- The strings are stored at module level, outside any function, to avoid indentation interference

#### 3. Recursive Restart and State Reset
**Problem:** Ensuring that a new game begins with a completely fresh state — a new word, empty guess list, and zero wrong count — without any bleed-over from the previous round.

**Solution:**
- The `play_hangman()` function is called recursively upon accepting the replay prompt
- Because all state variables (`word`, `guessed_letters`, `wrong_guesses`) are local to the function, each invocation starts with a clean slate automatically
- A separator line (`=` × 40) is printed before the recursive call to visually distinguish rounds

#### 4. Case Sensitivity
**Problem:** A player guessing `'L'` rather than `'l'` would not match the lowercase word, causing frustration.

**Solution:**
- All words in the list are stored in lowercase
- Every guess is passed through `.lower()` immediately upon input
- This ensures matching is always case-insensitive without requiring the word list to handle multiple cases

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.x (no version-specific features used; compatible with Python 3.6+)
- No external packages required — uses only the Python standard library

### Installation Steps

1. Download or clone the repository
2. Ensure `hangman.py` is saved to your desired directory
3. Run the programme from your terminal:

```bash
python hangman.py
```

The game will launch immediately with no configuration required.

---

## 📖 Usage Guide

### Starting the Game
Upon launching, the programme selects a city at random and displays:
- A welcome message
- The number of letters in the hidden word
- The initial (empty) gallows
- The word displayed as underscores (e.g. `_ _ _ _ _ _ _ _ _ _` for `nottingham`)

### Making a Guess
At each turn, type a single letter and press Enter. The game will respond with one of the following:

| Outcome | Message |
|---|---|
| Correct guess | `✓ Correct! 'x' is in the word.` |
| Incorrect guess | `✗ Wrong! 'x' is not in the word.` |
| Already guessed | `You already guessed that letter!` |
| Invalid input | `Please enter only one letter!` |

### Winning
The game ends in victory when all letters in the city name have been correctly guessed. A congratulations message is displayed along with the full word.

### Losing
If six incorrect guesses are made, the completed hangman figure is displayed and the correct city name is revealed.

### Playing Again
After each round (win or loss), you will be asked:

```
Do you want to play again? (yes/no):
```

Enter `yes` or `y` to start a new round, or `no` (or any other input) to exit.

---

## 🔧 Technical Implementation

### Key Technologies
- **Python 3:** Core programming language
- **random Module:** Random word selection via `random.choice()`
- **String Methods:** `.lower()`, `.isalpha()`, `len()` for input processing
- **f-Strings:** Dynamic output formatting throughout the game loop

### Design Decisions
- **Single Function Architecture:** The entire game logic resides in one function (`play_hangman()`), keeping the code straightforward and easy to follow
- **List-Indexed Stages:** The `hangman_stages` list is directly indexed by `wrong_guesses`, removing the need for conditional logic to select the correct visual
- **Stateless Restart:** Recursive calling of `play_hangman()` provides clean state reset without requiring explicit variable clearing

### Data Flow
1. `random.choice(words)` → selects target word
2. Player input → `.lower()` → validation checks
3. Valid input → appended to `guessed_letters`
4. `word` iterated → `display` string rebuilt
5. Win/loss check → output result → replay prompt

---

## ⚠️ Known Limitations

### Gameplay
- **Fixed Word Pool:** Only 12 cities are available; experienced players will learn the full list quickly
- **No Difficulty Setting:** Word length and letter frequency are not factored into difficulty; there is no easy/hard mode
- **Recursive Replay Risk:** Repeated play in a single session uses recursive function calls, which could theoretically hit Python's default recursion limit (~1,000 calls) in extremely long sessions
- **No Same-Game Repeat Prevention:** The same city can be selected in consecutive rounds

### Input Handling
- **No Hint System:** Players receive no clues beyond the word length and letter positions
- **No Partial Word Guessing:** Players cannot attempt to guess the full word at once

### User Experience
- **Command-Line Only:** No graphical interface; output is entirely text-based
- **No Score Tracking:** Wins, losses, and streaks are not recorded between sessions
- **No Persistent High Score:** There is no file-based or database-backed record of past performance
- **Terminal Dependency:** Visual quality depends on the terminal's font and width; narrow terminals may misalign the ASCII art

### Technical
- **No Logging:** No error logging or session recording is implemented
- **Single File:** All logic, data, and configuration exist in one file, which limits scalability

---

## 🔮 Future Enhancements

### High Priority

#### Gameplay Improvements
- **Expanded Word List:** Add hundreds of UK cities, towns, and villages — or load words dynamically from a file
- **Difficulty Levels:** Implement easy (8 attempts), medium (6 attempts), and hard (4 attempts) modes
- **Full Word Guess:** Allow the player to attempt to guess the entire city name at once, at the cost of a wrong guess if incorrect
- **Hint System:** Provide an optional hint (e.g. country or region) that costs one guess to reveal

#### Loop-Based Replay
- **Iterative Restart:** Replace the recursive `play_hangman()` call with a `while True` loop to eliminate recursion depth concerns and improve robustness for extended sessions

### Medium Priority

#### Score and Progress Tracking
- **Session Score:** Track wins and losses within a single session and display a summary on exit
- **Persistent Leaderboard:** Save scores to a local file (e.g. JSON or CSV) and display a high-score table
- **Streak Counter:** Record and display the player's current winning streak

#### User Experience
- **Coloured Terminal Output:** Use the `colorama` library to colour correct guesses green, wrong guesses red, and the gallows yellow
- **Clear Screen Between Turns:** Use `os.system('cls'/'clear')` to refresh the terminal view on each turn for a cleaner presentation
- **Category Selection:** Allow players to choose between categories (e.g. English cities, Scottish cities, Welsh cities) before each round

### Lower Priority

#### Extended Features
- **Multiplayer Mode:** One player enters a custom word; a second player guesses it
- **Timed Mode:** Add a countdown timer per guess for an extra challenge
- **Graphical Interface:** Implement a GUI version using `tkinter` for a more accessible experience
- **Web Version:** Port the game to a browser-based interface using Flask or Django
- **Mobile Application:** Develop an iOS/Android version using a cross-platform framework

---

## 📝 Acknowledgements

This project was developed as a personal programming exercise to strengthen core Python development skills. The game demonstrates practical application of:

- Control flow and loop logic
- List and string manipulation
- Input validation and error handling
- Recursive function design
- ASCII art and terminal-based user interface construction

---

**Version:** 1.0
**Last Updated:** 14 February 2026
**Developed By:** Arda Sevgi
