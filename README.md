# QuizCraft – Terminal Quiz Game

A quiz game that runs in the terminal, built in Python for the SkillMe Python Engineering internship.

## Features

- Loads questions from a text file
- Skips blank and badly formatted lines
- Shuffles questions and lets you choose how many to answer
- Accepts more than one correct answer
- Ignores capital letters and extra spaces at the start or end
- Shows your score, percentage and missed questions
- Lets you play again

## Requirements

Python 3.6 or newer. No extra packages.

## How to run

```
python quiz.py
```

On macOS or Linux you may need `python3 quiz.py`.

## Adding questions

Write one question per line in `questions.txt`:

```
Question|answer
Question|answer1,answer2
```

A `|` separates the question from the answer. Commas separate accepted answers, so one answer cannot contain a comma. Neither questions nor answers can contain `|`.

## Project files

- `quiz.py`: the game
- `questions.txt`: the questions
- `README.md`: this file
