# Data

This folder holds the datasets used in the tweet analytics project.

## Folders
| Folder | Purpose |
|---|---|
| `raw/` | Original dataset, kept unchanged |
| `processed/` | Cleaned dataset with calculated columns |

## Data flow
1. The original file is stored in `raw/`.
2. `scripts/clean_data.py` removes invalid rows and adds calculated columns.
3. The result is saved in `processed/`.

## Summary
| Item | Value |
|---|---|
| Original rows | 1,181 |
| Removed rows | 15 |
| Usable rows | 1,166 |
| Period | 1 June 2020 to 19 October 2020 |
