# Scripts

`clean_data.py` builds the cleaned workbook from the raw dataset.

## Steps performed
1. Reads `data/raw/Tweet.xlsx`.
2. Separates rows with invalid dates.
3. Adds date, content, click and interaction columns.
4. Adds classifications for Tasks 2, 4 and 6.
5. Creates the date table and notes.
6. Saves `data/processed/Tweet_cleaned.xlsx`.

## How to run
From the project root:

    pip install -r requirements.txt
    python scripts/clean_data.py

The script overwrites the cleaned file. Open it in Excel and save it so formula values are stored.
