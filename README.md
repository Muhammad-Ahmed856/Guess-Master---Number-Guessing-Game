# Guess Master — Number Guessing Game

A simple, terminal-based number guessing game implemented in Python.

Features
- Easy-to-play command-line game where the player guesses a randomly chosen number.
- Feedback for each guess (too high / too low) and a count of attempts.

Requirements
- Python 3.8+ (install from https://www.python.org/)
- If used, any third-party dependencies should be listed in `requirements.txt`.

Installation
1. Clone or download this repository.
2. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies (if any):

```powershell
pip install -r requirements.txt
```

Usage
- Run the game using the main script:

```powershell
python Guess_Master.py
```

- The game will prompt you to guess a number and give hints until you find it.

Files
- `Guess_Master.py` — main game script.

How it works
- The program chooses a random integer within a configured range and asks the player to guess.
- After each guess the program tells the player whether the target number is higher or lower, and counts attempts.

Contributing
- Bug reports, feature requests and pull requests are welcome. Please open an issue first to discuss larger changes.

License
- This project is provided under the terms found in the `LICENSE` file in the repository.

Enjoy the game! Pull requests welcome if you'd like new features (difficulty levels, high-score saving, GUI, etc.).