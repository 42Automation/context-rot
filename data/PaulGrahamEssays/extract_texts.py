import csv
import re
import sys

csv_file = "paul_graham_essays.csv"

count = 0

# Read the CSV file and process each row
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    # Verify that required columns exist
    required_columns = {"id", "title", "date", "text"}
    if not required_columns.issubset(set(reader.fieldnames)):
        print(f"Error: CSV file must contain columns: {', '.join(required_columns)}")
        sys.exit(1)

    for row in reader:
        title = row["title"]

        # Replace whitespaces with underscores and remove/replace invalid filename characters
        # Keep only alphanumeric, spaces, underscores, and hyphens, then replace spaces with underscores
        title = re.sub(r"[^\w\s-]", "", title).replace(" ", "_").replace("-", "_")

        # Ensure the title is not empty after sanitization
        if not title:
            title = "untitled"

        filename = f"{title}.txt"

        # Write the text content to the file
        with open(filename, "w", encoding="utf-8") as out_file:
            out_file.write(row["text"])

        count += 1

print(f"{count} text files created successfully.")
