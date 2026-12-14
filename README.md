# CCIS261 Week 10 VIBE

A command-line student records manager written in Python.

## Run

```bash
python3 VIBE.py
```

Use the menu to add, rename, find, list, or remove students and record test scores.
Scores must be from 0 to 100. The program displays each student's average and
letter grade: A (90-100), B (80-89), C (70-79), D (60-69), or F (below 60).
Students without scores have no calculated grade yet.

Records are saved automatically in `students.json` next to the program, so they
are available the next time it runs.
