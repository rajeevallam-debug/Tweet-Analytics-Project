# Tweet Analytics Project
Analysis of tweet performance across six tasks (see `docs/tasks.md`).

## Status
Data cleaning and tweet-level classifications are done. Charts and conclusions are not yet built.

## Structure
- `data/raw/` original dataset (1,181 rows)
- `data/processed/` cleaned workbook (1,166 rows); see its `Notes` sheet for assumptions
- `scripts/clean_data.py` rebuilds the cleaned workbook
- `docs/` task list
- `dashboard/` for your charts
- `tasks/` one folder per task, with its data and notes
- `images/` chart screenshots
- `reports/` final write-up

## Run
    pip install -r requirements.txt
    python scripts/clean_data.py

Open the rebuilt workbook in Excel and save it so formula values are calculated and stored.

## Limitations
- No username or content type column.
- No links found in tweet text.
- Times are treated as UTC.
