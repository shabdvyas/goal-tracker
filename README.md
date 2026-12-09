# Goal Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Set measurable goals, log progress, and watch the progress bar fill up.

## Features

- Goals with a numeric target and a unit (books, km, projects…)
- Log incremental progress; goals auto-mark ACHIEVED at 100%
- Visual progress bars and percentages
- Goals saved to `goals.json`

## How to Run

```bash
python3 goal_tracker.py --demo
python3 goal_tracker.py add "Read 12 books" 12 books
python3 goal_tracker.py progress 1 3
python3 goal_tracker.py list
python3 goal_tracker.py
```

## Example output

```
Your Goals
-------------------------------------------------------
1. Read 12 books
   [########------------] 5/12 books  42%
2. Build 100 GitHub projects
   [###############-----] 76/100 projects  76%
3. Run 50 km this month
   [####----------------] 12/50 km  24%
```

## Author

Author: Shabd Vyas
