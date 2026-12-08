# Save the Penny - Personal Expense Tracker

Python expense tracker with a virtual pet, Piggy, whose mood changes with your spending.

## Run
```
pip install -r requirements.txt
python main.py
```

## Files
- `main.py` - menu, `Piggy` class, CSV load/save, pie chart
- `piggy_utils.py` - user-defined module (categories, input validation, mood)
- `expenses.csv` - saved expenses (one file = one month)
- `screenshots/` - menu, outputs and pie chart

## Piggy's mood
| Budget used | Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |

## Badges
First Step (1st expense), Record Keeper (10 expenses), Smart Saver (10+ expenses and under 80% of budget).
