# 🎮 Hangman Game (Python)

A text-based Hangman game implementation in Python where the computer selects a random word and the player guesses it letter by letter with strategic gameplay mechanics.

---

## 👤 Author Details

| Field | Details |
|-------|---------|
| **Name** | Yoshithaa Sree G |
| **PRN Number** | [250200248] |
| **Section** | [3] |
| **Time Spent** | 3 days |

---

## 📝 Assignment Details

This project implements a complete Hangman game as part of Problem Set 2 in a Computer Science coursework. The game features an interactive command-line interface with multiple difficulty modes, a warning system, and an intelligent hint system that suggests possible words based on current progress.

---

## 🎯 Overview

### Game Concept
Hangman is a classic word-guessing game where:
- The computer randomly selects a word from a word list
- The player has **6 guesses** to identify the word
- Players guess **one letter at a time**
- The game reveals all instances of a correct guess
- Incorrect guesses progressively narrow the player's chances

### Game Modes

#### 🎲 **Standard Hangman**
- Classic gameplay with scoring system
- Warning system for invalid inputs
- Direct guess feedback

#### 💡 **Hangman with Hints**
- All features of Standard Hangman
- Use `*` to reveal possible word matches
- Strategic hint usage to improve word prediction

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🛡️ **Warning System** | 3 warnings for invalid inputs before losing guesses |
| 🎯 **Guess Limit** | 6 guesses per game |
| 🔤 **Vowel Penalty** | Incorrect vowel = -2 guesses |
| 🔤 **Consonant Penalty** | Incorrect consonant = -1 guess |
| 💡 **Hint System** | Use `*` to see all possible matching words |
| 📊 **Score Calculation** | Score = Remaining Guesses × Unique Letters in Word |
| 🔄 **Case Insensitive** | Accept both uppercase and lowercase input |
| ⛔ **Error Handling** | Robust validation for invalid inputs and repeated guesses |

---

## 📂 Files

| File | Purpose |
|------|---------|
| `hangman.py` | Main game implementation with both modes |
| `hangman_trial.py` | Testing and trial version |
| `words.txt` | Word database for the game (must be in same folder) |

---

## 🚀 How to Run

### Prerequisites
```
Python 3.x
words.txt (must be in the same directory as hangman.py)
```

### Launch the Game

```bash
# Run the game
python hangman.py

# Run the trial version
python hangman_trial.py
```

**⚠️ Important:** Ensure `words.txt` is in the same folder as the Python script. The program uses:
```python
file_path = os.path.join(os.path.dirname(__file__), "words.txt")
```
This automatically locates the word file relative to the script location.

---

## 🎮 Game Rules

### Input Validation
- ✅ Accept **only single letters** (a-z)
- ❌ Reject numbers, special characters, or multiple letters
- Invalid inputs consume a **warning** (or 1 guess if warnings are exhausted)

### Guess Handling
- 🚫 **Repeated Guesses:** Cannot guess the same letter twice - the game informs you and remains unchanged
- ✅ **Correct Guesses:** All instances of the letter are revealed
- ❌ **Wrong Guesses:** Deduct guesses based on letter type

### Penalty System
- **Vowels (a, e, i, o, u):** Wrong guess = -2 guesses
- **Consonants:** Wrong guess = -1 guess
- **Invalid Input:** Use 1 warning (if available) or -1 guess (if no warnings)

### Win/Loss Conditions
- 🏆 **Win:** Guess all letters before running out of guesses
- 😢 **Loss:** Reach 0 guesses without completing the word
- Display secret word on game over

---

## 💡 Using Hints (Hint Mode Only)

Type `*` during gameplay to reveal possible word matches:

```
Please guess a letter: *
Available letters: abcdefghijklmnopqrstuvwxyz

Possible matches: python programming challenge ...
```

The hint system shows all words that match the current game state with:
- Correct letters in their positions
- Blanks (`_`) for unrevealed letters
- No previously guessed letters in unrevealed positions

---

## ⚙️ Core Functions Reference

| Function | Parameters | Returns | Purpose |
|----------|-----------|---------|---------|
| `load_words()` | None | list | Loads word list from words.txt |
| `choose_word(wordlist)` | list | string | Selects random word from list |
| `is_word_guessed(secret_word, letters_guessed)` | string, list | boolean | Checks if word is complete |
| `get_guessed_word(secret_word, letters_guessed)` | string, list | string | Returns word with blanks and guessed letters |
| `get_available_letters(letters_guessed)` | list | string | Returns all unguessed letters |
| `match_with_gaps(my_word, other_word)` | string, string | boolean | Checks if word matches pattern |
| `show_possible_matches(my_word)` | string | None | Prints all matching words |

---

## 🎲 Game Modes

### 1️⃣ **Standard Hangman Mode**
```python
secret_word = choose_word(wordlist)
hangman(secret_word)
```

- No hints available
- Direct gameplay
- Suitable for traditional Hangman experience

### 2️⃣ **Hangman with Hints Mode**
```python
secret_word = choose_word(wordlist)
hangman_with_hints(secret_word)
```

- Press `*` to see possible words
- Same rules as standard mode
- Better for learning word patterns

---

## 🔮 Hint System Functions

### `match_with_gaps(my_word, other_word)`
**Purpose:** Determines if a candidate word matches the current game state

**Logic:**
- Correctly guessed letters must match exactly
- Blanks (`_`) represent unrevealed positions
- Revealed letters cannot appear in unrevealed positions

**Example:**
```
my_word = "p _ _ h o n"
other_word = "python"
Result: True (matches pattern)
```

### `show_possible_matches(my_word)`
**Purpose:** Displays all valid words matching the current game pattern

**Output:** Space-separated list of matching words, or "No matches found"

---

## 📋 Example Gameplay

### Sample Game Session - Standard Mode

```
WELCOME TO HANGMAN !!!
The word has  6  letters

You have  6  guesses left.
Available letters:  abcdefghijklmnopqrstuvwxyz
-----------------------------------------
Please guess a letter: e
great guess!!
_ _ _ _ _ e

You have  6  guesses left.
Available letters:  abcdfghijklmnopqrstuvwxyz
-----------------------------------------
Please guess a letter: a
oops the letter is not in my word ! 
you have  4  left !
_ _ _ _ _ e

You have  4  guesses left.
Available letters:  bcdfghijklmnopqrstuvwxyz
-----------------------------------------
Please guess a letter: p
great guess!!
p _ _ _ _ e

...continues...

congratulations! you have won the game !
\^o^/
Your total score is: 15
-------------------***-------------------
```

### Sample Hint Usage

```
Please guess a letter: *
Available letters: abcdefghijklmnopqrstuvwxyz

Possible matches: python poodle praise ...
-----------------------------------------
```

---

## ⚠️ Error Handling

### Invalid Input Scenarios

| Scenario | Action | Result |
|----------|--------|--------|
| Number or symbol entered | Check warnings | Warning consumed or -1 guess |
| Multiple characters | Check warnings | Warning consumed or -1 guess |
| Empty input | Check warnings | Warning consumed or -1 guess |
| Repeated letter | Notify player | No change, game continues |
| File not found | Auto-locate | Uses `os.path.join()` for relative path |

### Warning System
- Players receive **3 warnings** for invalid inputs
- After 3 warnings → Invalid inputs cost 1 guess
- Warnings do **not** regenerate during gameplay

### File Path Handling
```python
# Automatically finds words.txt in the same directory
file_path = os.path.join(os.path.dirname(__file__), "words.txt")
```

---

## 🏆 Scoring System

**Formula:** `Score = Remaining Guesses × Unique Letters in Secret Word`

### Example Calculations

| Scenario | Guesses Left | Unique Letters | Score |
|----------|--------------|-----------------|-------|
| Guess "python" with 5 guesses left | 5 | 6 | **30** |
| Guess "hello" with 3 guesses left | 3 | 4 | **12** |
| Guess "apple" with 6 guesses left | 6 | 4 | **24** |

---

## 📦 Requirements

```
✓ Python 3.x
✓ words.txt (included)
✓ Standard library: random, string, os
```

**No external packages required!**

---

## 📌 Important Notes

- 🔤 **Case Insensitivity:** Input `E` and `e` are treated identically
- 📖 **Word Database:** All words in words.txt are lowercase
- 💡 **Hints Only in Hint Mode:** `*` command is unavailable in standard mode
- ⏱️ **Game Duration:** Average game takes 2-5 minutes
- 🎲 **Word Randomization:** Different word each game session

---

## 🎓 Learning Outcomes

This project demonstrates:
- 🔤 String manipulation and character checking
- 🔄 Loop control and game state management
- ✔️ Input validation and error handling
- 📊 Algorithm design (pattern matching)
- 📁 File I/O operations
- 🛡️ Exception handling with os.path
- 🎮 Interactive gameplay programming

---

## 🤝 Collaborators

None

---

## 📄 License

This is a coursework assignment from Computer Science coursework.

---

**Enjoy the game! 🎉**

*Good luck defeating the Hangman!* 🎯

