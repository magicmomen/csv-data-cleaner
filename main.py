import csv

file_path = "/storage/emulated/0/test_files/messy_data.csv"
output_path = "/storage/emulated/0/test_files/cleaned_data.csv"

with open(file_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

header = rows[0]
data_rows = rows[1:]

cleaned_rows = []
seen = set()  # tracks rows we've already kept, to catch duplicates
log = []

for row in data_rows:
    # Trim whitespace and standardize capitalization for each cell
    cleaned = [cell.strip() for cell in row]
    # Title-case the Name and City columns (index 0 and 2) for consistency
    cleaned[0] = cleaned[0].title()
    cleaned[2] = cleaned[2].title()

    # Build a "signature" of the row to detect duplicates (ignoring case/spacing)
    signature = tuple(cell.lower() for cell in cleaned)

    if signature in seen:
        log.append(f"Removed duplicate: {cleaned}")
        continue

    seen.add(signature)

    # Flag missing values instead of silently keeping blanks
    if cleaned[0] == "":
        log.append(f"Missing name in row: {cleaned}")
    if cleaned[1] == "":
        log.append(f"Missing email in row: {cleaned}")
    if cleaned[2] == "":
        log.append(f"Missing city in row: {cleaned}")

    cleaned_rows.append(cleaned)

# Write the cleaned data to a new file
with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(cleaned_rows)

print("Cleaning complete. Log:")
for entry in log:
    print("-", entry)

print(f"\nCleaned file saved to: {output_path}")