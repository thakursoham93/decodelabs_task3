# Project 3: AI Recommendation Logic

A beginner-friendly Python recommendation system. It collects user interests, matches them against item categories and tags, ranks matches, and displays recommendations.

## Requirements covered
- Takes user input (choices or interests).
- Matches preferences using keyword/category logic.
- Scores and sorts matching items.
- Displays recommended items and explains the matches.
- Runs continuously until the user types `exit`, `quit`, or `bye`.

## Project structure
```text
AI_Recommendation_Logic/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Run in VS Code
1. Install Python and the Microsoft Python extension.
2. Extract this ZIP and open the folder in VS Code.
3. Select **Terminal → New Terminal**.
4. Run `python main.py`. On Windows, `py main.py` also works.

No external libraries are needed.

## Example
```text
Your interests (or 'exit' to quit): python, ai, data

Recommended items:
1. Machine Learning Basics (Artificial Intelligence)
   Why recommended: matched ai, python
```

## How it works
1. Items are stored with names, categories, tags, and descriptions.
2. The user enters comma-separated interests.
3. The program compares interests with each item's tags and category.
4. Exact matches receive 2 points; partial matches receive 1 point.
5. Matching items are sorted by score and the highest-ranked are shown.

## Customize
Add more item dictionaries to the `ITEMS` list in `main.py`.

## Key skills
Logic building, pattern matching, user input handling, scoring, sorting, and basic recommendation concepts.

## Note
This is a rule-based learning project. It does not train a machine-learning model or use collaborative filtering.
