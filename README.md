# CSV Data Cleaner

A Python script that automatically cleans messy CSV/spreadsheet data — 
built for the common case of client data exports full of duplicates, 
inconsistent formatting, and missing values.

## What it does
- Removes exact and near-duplicate rows (ignoring case/spacing differences)
- Trims extra whitespace from every field
- Standardizes text capitalization (e.g. "new york" -> "New York")
- Flags rows with missing critical fields (name, email, city, etc.) 
  instead of silently deleting them
- Saves a cleaned copy of the file, and prints a log of every change made

## Usage
1. Set `file_path` to your input CSV
2. Set `output_path` to where you want the cleaned file saved
3. Run `csv_cleaner.py`
4. Check the printed log to review what was cleaned or flagged

## Example
Input row: `"  john smith", "JOHN@EMAIL.COM ", "new york"`
Output row: `"John Smith", "JOHN@EMAIL.COM", "New York"`
