
# Number Guessing Game & Word Counter

**Project 02 – Python Programming**  

## 1. Project overview

This project combines two command-line tools in one Python program:

1. **Number Guessing Game:** the computer selects a random integer from 1 to 100. The player gets up to 10 valid guesses. The program gives “Too high” or “Too low” hints, counts attempts, calculates a score, allows replay, and keeps the best score during the current run.
2. **Word Counter:** reads a UTF-8 text file, converts text to lowercase, removes English punctuation, counts words, and displays total words, unique words, and the ten most frequent words.

## 2. Project files

```text
number_guessing_game_word_counter/
├── main.py             # Complete Python program
├── sample.txt          # Example input text for the word counter
├── README.md           # Project instructions
├── README.pdf          # PDF version of these instructions
└── sample_output.txt   # Example terminal runs
```

## 3. Requirements

- Python 3.10 or newer
- Visual Studio Code
- Python extension for VS Code (recommended)
- No third-party Python packages are needed; the program uses Python's standard library.

## 4. Run in VS Code

1. Open VS Code.
2. Select **File → Open Folder** and choose the extracted project folder.
3. Open `main.py`.
4. Open the terminal using **Terminal → New Terminal**.
5. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use:

   ```bash
   py main.py
   ```

7. Select an option from the menu by entering `1`, `2`, or `3`.

## 5. Menu options

- `1` – Play the Number Guessing Game.
- `2` – Count words in a text file. Press Enter to use `sample.txt`, or type another file path.
- `3` – Quit the program.

## 6. Scoring rule

The game starts with 100 points. Each incorrect valid guess reduces the score by 10 points. Invalid input and numbers outside 1–100 do not use an attempt. A correct guess ends the round. If all 10 attempts are used, the score is 0. The best score is kept while the program remains running.

## 7. Word counter details

The program opens the selected file with `with open(..., encoding="utf-8")`, so the file is closed safely. It handles a missing file with a helpful message. Text is converted to lowercase and punctuation is removed using `str.translate`; words are counted with `collections.Counter`. The ten most common words are printed in descending frequency order.

**Note:** Very common words such as “the”, “is”, and “and” are included. The program does not remove stop words.

## 8. Example output

See `sample_output.txt` for example game and word-counter sessions. The secret number and game hints vary because the game uses random numbers. Your word-count result for the included `sample.txt` is repeatable.

## 9. Test checklist

- [ ] Start the program and select each menu option.
- [ ] Enter letters or blank input as a guess; the game should not crash.
- [ ] Enter 1 and 100 as boundary guesses.
- [ ] Check that high/low hints are displayed.
- [ ] Complete a round and verify attempts and score.
- [ ] Replay and verify that the best score is retained.
- [ ] Count words in `sample.txt`.
- [ ] Try a missing filename and check the friendly error message.
- [ ] Try an empty text file.

## 10. Concepts used

`random.randint()`, `while` loops, conditional statements, input validation, functions, variables, string methods, `str.translate()`, file handling with `with`, exception handling, dictionaries through `Counter`, and sorting by frequency.

## 11. Customization

- Change `max_attempts = 10` in `play_game()` to change the number of guesses.
- Change `random.randint(1, 100)` and the displayed range together if you want a different range.
- Change the scoring calculation if your instructor asks for a different scoring rule.

---
**Project:** Number Guessing Game & Word Counter  
**Language:** Python  
**Execution:** VS Code terminal
